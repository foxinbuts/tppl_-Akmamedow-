section .data
	message db "Hello", 0
	len equ $ - message				; Вычисляем длину строки
	buf times 16 db 0 				; 

section .text 
	global _start: 					; _start - точка входа для линковщика

_start:
	; Системный вызов write(1, msg, len) 
	mov rax, 1 						; Номер syscall: 1 = write
	mov rdi, 1 						; Файловый дескриптор: 1 = stdout
	mov rsi, message 				; Адрес строки
	mov rdx, len					; Длина строки
	syscall 						; Вызов ядра

	; Системный вызов exit(0)
	mov rax, 60 					; Номер syscall: 60 = exit 
	xor rdi, rdi					; Код возврата 0
	syscall 						; Вызов ядра

section	.data
	message db "Hello world!", 0xA ; -> Символ переноса строки "\n"
	len 	equ $ - message