.386
.MODEL FLAT
OPTION CASEMAP:NONE

PUBLIC _evaluate

.CODE
; int __cdecl evaluate(double x, double* result)
; Результат записывается по указателю; ошибки: 1 — аргумент, 2 — переполнение.
_evaluate PROC
    PUSH EBP
    MOV EBP, ESP
    SUB ESP, 2

    ; Сохраняем CWR и инициализируем сопроцессор; стек x87 пуст.
    FNSTCW WORD PTR [EBP-2] ; Стек x87 без изменений.
    FINIT                    ; Стек x87 очищен.

    ; Проверяем знак, конечность и ненулевое значение x.
    MOV EAX, DWORD PTR [EBP+12]
    TEST EAX, 80000000h
    JNZ invalidArgument

    MOV ECX, EAX
    AND ECX, 7FF00000h
    CMP ECX, 7FF00000h
    JE invalidArgument

    MOV ECX, EAX
    AND ECX, 7FFFFFFFh
    OR ECX, DWORD PTR [EBP+8]
    JZ invalidArgument

    MOV EDX, DWORD PTR [EBP+16]

    ; FYL2X считает x*log2(x), затем умножаем на ln(2).
    FLD QWORD PTR [EBP+8]       ; ST(0)=x.
    FLD ST(0)                   ; ST(0)=x, ST(1)=x.
    FYL2X                       ; ST(0)=x*log2(x); глубина стека 1.
    FLDLN2                      ; ST(0)=ln(2), ST(1)=x*log2(x).
    FMULP ST(1), ST(0)          ; ST(0)=x*ln(x); глубина стека 1.
    FSTP QWORD PTR [EDX]         ; Результат записан; стек x87 пуст.
    FNSTSW AX                   ; Читаем состояние; стек x87 пуст.
    TEST AX, 8                  ; Проверяем флаг переполнения.
    JNZ overflowResult
    XOR EAX, EAX
    JMP cleanup

overflowResult:
    MOV EAX, 2
    JMP cleanup

invalidArgument:
    MOV EAX, 1

cleanup:
    FNCLEX                       ; Очищаем флаги исключений; стек x87 пуст.
    FLDCW WORD PTR [EBP-2]       ; Восстанавливаем CWR; стек x87 пуст.
    MOV ESP, EBP
    POP EBP
    RET
_evaluate ENDP
END
