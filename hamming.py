import random


def codificar(datos):
    if len(datos) != 4 or any(b not in '01' for b in datos):
        raise ValueError('Ingrese exactamente cuatro bits')
    a,b,c,d = map(int, datos)
    return [a^b^d,a^c^d,a,b^c^d,b,c,d]


def sindrome(v):
    if len(v)!=7 or any(b not in (0,1) for b in v):
        raise ValueError('Se requieren siete bits')
    a,b,c,d,e,f,g=v
    return (a^c^e^g)+2*(b^c^f^g)+4*(d^e^f^g)


def decodificar(v):
    corregido=list(v)
    s=sindrome(corregido)
    if s:
        corregido[s-1]^=1
    datos=''.join(str(corregido[i]) for i in (2,4,5,6))
    return datos,corregido,s


class CanalHalfDuplex:
    def __init__(self):
        self.ocupado=False

    def transmitir(self, palabra, direccion, error=True, posicion=None):
        if direccion not in ('A->B','B->A'):
            raise ValueError('Direccion invalida')
        if self.ocupado:
            raise RuntimeError('Canal ocupado')
        self.ocupado=True
        try:
            salida=list(palabra)
            p=(random.randint(1,len(salida)) if posicion is None else posicion) if error else 0
            if error:
                if not 1<=p<=len(salida):
                    raise ValueError('Posicion invalida')
                salida[p-1]^=1
            return salida,p
        finally:
            self.ocupado=False


def ber(a,b):
    if len(a)!=len(b) or not a:
        raise ValueError('Bloques incompatibles')
    return sum(x!=y for x,y in zip(a,b))/len(a)


def experimento(n=1000):
    canal=CanalHalfDuplex()
    antes=despues=0
    for i in range(n):
        datos=format(random.randrange(16),'04b')
        original=codificar(datos)
        recibido,_=canal.transmitir(original,'A->B' if i%2==0 else 'B->A')
        _,corregido,_=decodificar(recibido)
        antes+=sum(a!=b for a,b in zip(original,recibido))
        despues+=sum(a!=b for a,b in zip(original,corregido))
    return antes,despues,7*n


def main():
    canal=CanalHalfDuplex()
    while True:
        print('\nUPSE | Laboratorio Hamming (7,4)\n1. Transmitir bloque\n2. Reporte BER (1000 bloques)\n3. Salir')
        opcion=input('Opcion: ')
        if opcion=='3': break
        if opcion=='1':
            try:
                datos=input('Cuatro bits: ')
                original=codificar(datos)
                direccion=input('Direccion A->B (1) o B->A (2): ')
                if direccion not in ('1','2'): raise ValueError('Direccion invalida')
                recibido,p=canal.transmitir(original,'A->B' if direccion=='1' else 'B->A')
                recuperado,corregido,s=decodificar(recibido)
                print('Codificado:',original,'\nRecibido:',recibido,'\nError inyectado:',p,'\nSindrome:',format(s,'03b'),'\nCorregido:',corregido,'\nDatos recuperados:',recuperado)
                print('BER antes: {:.2%}; despues: {:.2%}'.format(ber(original,recibido),ber(original,corregido)))
            except ValueError as e: print(e)
        elif opcion=='2':
            a,b,t=experimento()
            print('Bits:',t,'Errores antes:',a,'Errores despues:',b)
            print('BER antes: {:.2%}; despues: {:.2%}'.format(a/t,b/t))
        else: print('Opcion invalida')

if __name__=='__main__': main()
