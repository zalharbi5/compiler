myfunc1:
push x
pop r2
cmp r2,0
be else
push 7
push 7
pop r1
pop r2
add r2, r1
push r2
pop y
else:
ret
myfunc2:
while:
push z
pop r2
cmp r2,0
be endwhile
push 5
push 5
pop r1
pop r2
add r2, r1
push r2
pop p
b while
endwhile:
ret
main:
call myfunc1
call myfunc2
exit
push x
pop r2
cmp r2,0
be else
push 1
push 1
pop r1
pop r2
add r2, r1
push r2
pop y
else:
