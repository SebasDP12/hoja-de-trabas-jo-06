# =========================================
# ANALIZADOR Y TRADUCTOR A ENSAMBLADOR
# =========================================

class NodoAST:
    def generar(self, data, text):
        pass


# ==========================
# PRINT
# ==========================

class Print(NodoAST):
    def __init__(self, texto, label):
        self.texto = texto
        self.label = label

    def generar(self, data, text):
        data.append(f'{self.label} db "{self.texto}"')
        data.append(f'{self.label}_len equ $-{self.label}')

        text.append(f"""
    mov rax, 1
    mov rdi, 1
    mov rsi, {self.label}
    mov rdx, {self.label}_len
    syscall
""")


# ==========================
# PRINTLN
# ==========================

class Println(NodoAST):
    def __init__(self, texto, label):
        self.texto = texto + "\\n"
        self.label = label

    def generar(self, data, text):
        data.append(f'{self.label} db "{self.texto}"')
        data.append(f'{self.label}_len equ $-{self.label}')

        text.append(f"""
    mov rax, 1
    mov rdi, 1
    mov rsi, {self.label}
    mov rdx, {self.label}_len
    syscall
""")


# =========================================
# PARSER SIMPLE
# =========================================

def parsear(codigo):
    instrucciones = []
    contador = 0

    for linea in codigo:
        linea = linea.strip()

        if linea.startswith("print "):
            texto = linea.replace("print ", "").strip().replace('"','')
            instrucciones.append(Print(texto, f"msg{contador}"))
            contador += 1

        elif linea.startswith("println "):
            texto = linea.replace("println ", "").strip().replace('"','')
            instrucciones.append(Println(texto, f"msg{contador}"))
            contador += 1

    return instrucciones


# =========================================
# GENERAR ASM
# =========================================

def generar_asm(instrucciones):

    data = []
    text = []

    for inst in instrucciones:
        inst.generar(data, text)

    asm = f"""
section .data
{chr(10).join(data)}

section .text
global _start

_start:
{chr(10).join(text)}

    mov rax,60
    mov rdi,0
    syscall
"""

    return asm


# =========================================
# PROGRAMA DE EJEMPLO
# =========================================

codigo_fuente = [
'print "Hola"',
'println " Mundo"',
'println "Compiladores"'
]

ast = parsear(codigo_fuente)
asm_code = generar_asm(ast)

with open("program.asm","w") as f:
    f.write(asm_code)

print("Archivo program.asm generado")