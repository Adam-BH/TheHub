"""Compare la partie H avec les fichiers officiels de ST. usage : python3 verif_h.py <dossier>
Le dossier contient les dépôts cmsis-device-f1, cmsis-device-f4 (STMicroelectronics) et CMSIS_5 (ARM-software)."""
import sys,re,subprocess,tempfile,os
import partie_h as H
D=sys.argv[1];C=D+'/CMSIS_5/CMSIS/Core/Include'
def prog(dev,inc,corps):
    t=tempfile.mkdtemp();open(t+'/a.c','w').write(f'#define {dev}\n#include <stdio.h>\n#include <stddef.h>\n#include "{dev.lower()}.h"\nint main(void){{\n{corps}\nreturn 0;}}')
    r=subprocess.run(['gcc','-w','-I',f'{D}/{inc}/Include','-I',C,t+'/a.c','-o',t+'/a'],capture_output=True,text=True)
    if r.returncode:print(r.stderr[:3000]);sys.exit(1)
    return subprocess.run([t+'/a'],capture_output=True,text=True).stdout.split('\n')
TYPE={'RCC':'RCC_TypeDef','GPIO':'GPIO_TypeDef','AFIO':'AFIO_TypeDef','EXTI':'EXTI_TypeDef','NVIC':'NVIC_Type','SysTick':'SysTick_Type','SCB':'SCB_Type','USART':'USART_TypeDef','DMA_Channel':'DMA_Channel_TypeDef','DMA':'DMA_TypeDef','SPI':'SPI_TypeDef','I2C':'I2C_TypeDef','ADC':'ADC_TypeDef','TIM':'TIM_TypeDef','DMA_Stream':'DMA_Stream_TypeDef'}
def champ(per,reg,b,f4):
    r=re.sub(r'\[\d\]','',reg);p={'DMA_Channel':'DMA','DMA_Stream':'DMA_Sx'}.get(per,per);s='_' if per!='DMA_Stream' else ''
    if per=='SCB':
        return {'CFSR':None}.get(r,f'SCB_{r}_{b}')
    return {'ADC_SR_EOC':'ADC_SR_EOS','ADC_CR1_EOCIE':'ADC_CR1_EOSIE'}.get(f'{p}{s}{r}_{b}',f'{p}{s}{r}_{b}')   # EOC du manuel = EOS dans le .h
def regs(L,f4):
    o=[];att=[]
    for per,reg,off,bs in L:
        o.append(f'printf("%u\\n",(unsigned)offsetof({TYPE[per]},{reg}));');att.append((f'{per}.{reg}',off))
        for b,pos in bs:
            hi,lo=(pos.split('-')+[pos])[:2] if '-' in pos else (pos,pos);m=(2**(int(hi)-int(lo)+1)-1)<<int(lo)
            o.append(f'printf("%u\\n",(unsigned){champ(per,reg,b,f4)}_Msk);');att.append((f'{per}.{reg}.{b}',m))
    return o,att
o,att=regs(H.REGS,0)
for n,a in H.BASES.items():
    o.append(f'printf("%u\\n",(unsigned){n}_BASE);');att.append((n+'_BASE',a))
NOM={'GPIO%s'%k:'IOP%sEN'%k for k in 'ABCDEFG'}
for n,r,b in H.CLK:
    if b is not None:o.append(f'printf("%u\\n",(unsigned)RCC_{r}_{NOM.get(n,n+"EN")}_Pos);');att.append((f'horloge {n}',b))
for i,n in enumerate(H.IRQS):o.append(f'printf("%d\\n",{n}_IRQn);');att.append((n+'_IRQn',i))
for k,n,o_,a in [(0,*x) for x in H.NV]:o.append(f'printf("%u\\n",(unsigned)(NVIC_BASE+offsetof(NVIC_Type,{n})));');att.append(('adresse '+n,a))
for i,b in enumerate((0x40020000,0x40020400)):
    for k in range((7,5)[i]):o.append(f'printf("%u\\n",(unsigned)DMA{i+1}_Channel{k+1}_BASE);');att.append((f'DMA{i+1} canal {k+1}',b+H.CH[k]))
for n,a in [('USART1',0x40013804),('USART2',0x40004404),('USART3',0x40004804),('SPI1',0x4001300C),('SPI2',0x4000380C),('I2C1',0x40005410),('I2C2',0x40005810),('ADC1',0x4001244C)]:
    t=re.sub(r'\d$','',n);o.append(f'printf("%u\\n",(unsigned)({n}_BASE+offsetof({t}_TypeDef,DR)));');att.append((n+' DR',a))
def compare(nom,r,att):
    bad=[(n,hex(v),hex(int(x))) for (n,v),x in zip(att,r) if int(x)!=v];print(nom,len(att),'valeurs,',len(bad),'écart(s)',bad)
compare('F1',prog('STM32F103xE','cmsis-device-f1','\n'.join(o)),att)
o,att=regs(H.F4R,1)
for n,a in H.F4B.items():o.append(f'printf("%u\\n",(unsigned){n}_BASE);');att.append((n+'_BASE F4',a))
for n,v in [('DMA1_Stream0',11),('DMA1_Stream6',17),('DMA1_Stream7',47),('DMA2_Stream0',56),('DMA2_Stream4',60),('DMA2_Stream5',68),('DMA2_Stream7',70),('USART6',71),('USART1',37),('USART2',38),('EXTI15_10',40)]:o.append(f'printf("%d\\n",{n}_IRQn);');att.append((n+' F4',v))
for f,v in [('HTIF0',4),('TCIF0',5),('HTIF1',10),('TCIF1',11),('HTIF2',20),('TCIF2',21),('HTIF3',26),('TCIF3',27)]:o.append(f'printf("%u\\n",(unsigned)DMA_LISR_{f}_Pos);');att.append((f,v))
for n in (0,7):o.append(f'printf("%u\\n",(unsigned)DMA2_Stream{n}_BASE);');att.append((f'F4 stream {n}',0x40026400+0x10+0x18*n))
compare('F4',prog('STM32F401xE','cmsis-device-f4','\n'.join(o)),att)
# noms des handlers dans le fichier startup
S=open(D+'/cmsis-device-f1/Source/Templates/gcc/startup_stm32f103xe.s').read();print('handlers absents du startup :',[n for n in H.IRQS if f'.word {n}_IRQHandler' not in S and f'.word	{n}_IRQHandler' not in S],[n for _,n in H.EX if f'{n}_Handler' not in S])
# .h minimal : mêmes offsets et mêmes bases que ST
h=open('code/mini_f103.h').read();t=tempfile.mkdtemp();L=re.findall(r'typedef struct \{(.*?)\} (\w+);',h,re.S);ch=[]
for corps,ty in L:
    for x in re.sub(r'volatile uint8_t|\bR\b','',corps).replace(';',',').split(','):
        x=x.strip();n=re.sub(r'\[.*','',x)
        if n and not re.match(r'R\d',n):ch.append((ty,n))
bs=[b for b in re.findall(r'#define (\w+) +\(\(',h)]
pr=''.join(f'printf("{a}.{b} %u\\n",(unsigned)offsetof({a},{b}));' for a,b in ch)+''.join(f'printf("{b} %u\\n",(unsigned)(unsigned long){b});' for b in bs)
open(t+'/m.c','w').write('#include <stdio.h>\n#include <stddef.h>\n'+h+'int main(void){'+pr+'return 0;}');subprocess.run(['gcc','-w',t+'/m.c','-o',t+'/m'],check=True)
x=subprocess.run([t+'/m'],capture_output=True,text=True).stdout.split('\n');y=prog('STM32F103xE','cmsis-device-f1',pr);print('.h minimal',len(ch)+len(bs),'valeurs, écarts :',[(a,b) for a,b in zip(x,y) if a!=b])
for f in ('programmes.c','usart_init.c','dma_init.c'):
    for e,args in (('mini_f103.h',['-I','code']),('stm32f103xe.h',['-I',D+'/cmsis-device-f1/Include','-I',C])):
        open(t+'/p.c','w').write(f'#include "{e}"\nvolatile uint8_t c;extern uint32_t SystemCoreClock;\n'+open('code/'+f).read());r=subprocess.run(['gcc','-c','-Wall','-Wno-pointer-to-int-cast','-Wno-int-to-pointer-cast',*args,t+'/p.c','-o',t+'/p.o'],capture_output=True,text=True);print(f,e,'compile' if not r.returncode else 'ÉCHEC',r.stderr[:600])
