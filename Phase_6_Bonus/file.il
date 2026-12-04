push x
pop r2
cmp r2,0
be else_1
push 2
push 3
pop r1
pop r2
add r2, r1
push r2
pop m
else_1:
push y
pop r2
cmp r2,0
be else_2
push 5
push 5
pop r1
pop r2
add r2, r1
push r2
pop m
else_2:
while_1:
push a
pop r2
cmp r2,0
be endwhile_1
while_2:
push b
pop r2
cmp r2,0
be endwhile_2
push 7
push 7
pop r1
pop r2
add r2, r1
push r2
pop z
b while_2
endwhile_2:
b while_1
endwhile_1:
