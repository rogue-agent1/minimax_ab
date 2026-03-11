#!/usr/bin/env python3
"""Minimax with alpha-beta pruning (Tic-Tac-Toe AI)."""
import sys
def winner(b):
    for i in range(3):
        if b[i*3]==b[i*3+1]==b[i*3+2]!=' ': return b[i*3]
        if b[i]==b[i+3]==b[i+6]!=' ': return b[i]
    if b[0]==b[4]==b[8]!=' ': return b[0]
    if b[2]==b[4]==b[6]!=' ': return b[2]
    return None
def minimax(b,is_max,a,beta):
    w=winner(b)
    if w=='X': return 1
    if w=='O': return -1
    if ' ' not in b: return 0
    if is_max:
        v=-2
        for i in range(9):
            if b[i]==' ':
                b[i]='X'; v=max(v,minimax(b,False,a,beta)); b[i]=' '
                a=max(a,v)
                if a>=beta: break
        return v
    else:
        v=2
        for i in range(9):
            if b[i]==' ':
                b[i]='O'; v=min(v,minimax(b,True,a,beta)); b[i]=' '
                beta=min(beta,v)
                if a>=beta: break
        return v
b=list(sys.argv[1]) if len(sys.argv)>1 else list('         ')
player='X' if b.count('X')<=b.count('O') else 'O'
best_move,best_val=-1,-2 if player=='X' else 2
for i in range(9):
    if b[i]==' ':
        b[i]=player; val=minimax(b,player=='O',-2,2); b[i]=' '
        if (player=='X' and val>best_val) or (player=='O' and val<best_val):
            best_val=val; best_move=i
print(f"Best move for {player}: position {best_move} (value: {best_val})")
b[best_move]=player
for r in range(3): print(' '.join(b[r*3:r*3+3]))
