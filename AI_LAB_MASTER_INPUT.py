# AI LAB - ALL 13 SHORT SOLUTIONS WITH USER INPUT
# Copy any numbered section and run it separately.
# Standard library only. See README in ZIP for example inputs and algorithm notes.

# ==========================================================
# Q01_DFS_BFS
# ==========================================================
g = {v: [] for v in input('Nodes: ').split()}
for v in g:
    g[v] = input('Neighbours of '+v+': ').split()
start = input('Start: ')

def search(start, dfs):
    q, seen = [start], set()
    while q:
        u = q.pop() if dfs else q.pop(0)
        if u in seen: continue
        seen.add(u)
        print(u, end=' ')
        q.extend(g[u][::-1] if dfs else g[u])

print('DFS:', end=' ')
search(start, True)
print('\nBFS:', end=' ')
search(start, False)

# ==========================================================
# Q02_Vacuum
# ==========================================================
rooms = input('Room states (vacuum/dust/clean): ').split()
if rooms.count('vacuum')!=1 or any(x not in ('vacuum','dust','clean') for x in rooms):
    raise SystemExit('Enter exactly one vacuum and valid room states')
pos = rooms.index('vacuum')
rooms[pos] = 'clean'
print('Start:', pos)
for i in range(len(rooms)):
    if rooms[i] == 'dust':
        print('Move', pos, 'to', i)
        pos = i
        rooms[i] = 'clean'
        print('Clean', i)
print(rooms)

# ==========================================================
# Q03_Vacuum_Agents
# ==========================================================
initial = input('Room states (vacuum/dust/clean): ').split()
if initial.count('vacuum')!=1 or any(x not in ('vacuum','dust','clean') for x in initial):
    raise SystemExit('Enter exactly one vacuum and valid room states')

def agent(kind):
    rooms = initial.copy()
    p = rooms.index('vacuum')
    rooms[p] = 'clean'
    memory = {}
    utility = {'clean':10,'move':-1,'idle':0}
    print(kind, 'Start:', p)
    for _ in range(len(rooms)):
        if kind == 'Simple':
            target = p
        elif kind == 'Model':
            target = min((i for i in range(len(rooms)) if i not in memory),
                         key=lambda i: abs(i-p))
        else:
            dirty = [i for i in range(len(rooms)) if rooms[i]=='dust']
            if not dirty: break
            target = dirty[0] if kind=='Goal' else max(dirty, key=lambda i: utility['clean']+utility['move']*abs(i-p))
        if p != target: print('Move', p, 'to', target)
        p = target
        if rooms[p]=='dust':
            rooms[p] = 'clean'
            print('Clean', p)
        else: print('Clean already', p)
        if kind=='Model': memory[p] = rooms[p]
        if kind=='Simple' and _ < len(rooms)-1:
            print('Move', p, 'to', (p+1)%len(rooms))
            p = (p+1)%len(rooms)
    print(rooms)

for kind in ['Simple','Model','Goal','Utility']:
    agent(kind)

# ==========================================================
# Q04_UCS_IDDFS
# ==========================================================
from heapq import heappush, heappop

g = {v: [] for v in input('Nodes: ').split()}
for _ in range(int(input('Number of edges: '))):
    u,v,w = input('From To Weight: ').split()
    g[u].append((v,int(w)))
s,t = input('Source Goal: ').split()

def ucs(s,t):
    q = [(0,[s])]
    seen = set()
    while q:
        c,p = heappop(q)
        u = p[-1]
        if u==t: return p,c
        if u in seen: continue
        seen.add(u)
        for v,w in g[u]: heappush(q,(c+w,p+[v]))

def dls(p,t,d):
    if p[-1]==t: return p
    if d==0: return
    for v,w in g[p[-1]]:
        if v not in p:
            r = dls(p+[v],t,d-1)
            if r: return r

def iddfs(s,t):
    for d in range(len(g)):
        p = dls([s],t,d)
        if p: return p

print('UCS:', ucs(s,t))
print('IDDFS:', iddfs(s,t))

# ==========================================================
# Q05_Astar_IDAstar_RBFS
# ==========================================================
from heapq import heappush, heappop

g = {v: [] for v in input('Nodes: ').split()}
for _ in range(int(input('Number of edges: '))):
    u,v,w = input('From To Weight: ').split()
    g[u].append((v,int(w)))
s,t = input('Source Goal: ').split()
h = {v: float(input('Heuristic of '+v+': ')) for v in g}
inf = float('inf')

def astar(s,t):
    q = [(h[s],0,[s])]
    while q:
        f,c,p = heappop(q)
        if p[-1]==t: return p,c
        for v,w in g[p[-1]]:
            if v not in p: heappush(q,(c+w+h[v],c+w,p+[v]))

def ida(p,c,t,bound):
    f = c+h[p[-1]]
    if f>bound: return None,f
    if p[-1]==t: return p,c
    limit = inf
    for v,w in g[p[-1]]:
        if v not in p:
            r,b = ida(p+[v],c+w,t,bound)
            if r: return r,b
            limit = min(limit,b)
    return None,limit

def idastar(s,t):
    b = h[s]
    while b<inf:
        p,b = ida([s],0,t,b)
        if p: return p,b

def rbfs(p,c,f,t,limit):
    if p[-1]==t: return (p,c),f
    q = [[max(f,c+w+h[v]),c+w,p+[v]] for v,w in g[p[-1]] if v not in p]
    while q:
        q.sort()
        best = q[0]
        if best[0]>limit or best[0]==inf: return None,best[0]
        alt = q[1][0] if len(q)>1 else inf
        r,best[0] = rbfs(best[2],best[1],best[0],t,min(limit,alt))
        if r: return r,best[0]
    return None,inf

print('A*:', astar(s,t))
print('IDA*:', idastar(s,t))
print('RBFS:', rbfs([s],0,h[s],t,inf)[0])

# ==========================================================
# Q06_NQueens_HillClimbing
# ==========================================================
import random
n = int(input('Number of queens: '))
if n<1: raise SystemExit('Enter a positive number')

def cost(b):
    return sum(b[i]==b[j] or abs(b[i]-b[j])==j-i
               for i in range(n) for j in range(i+1,n))

def start(): return [random.randrange(n) for _ in range(n)]

def hill(mode):
    b = start()
    for _ in range(2000):
        if cost(b)==0: return b
        q = [b[:i]+[j]+b[i+1:] for i in range(n) for j in range(n) if j!=b[i]]
        better = [x for x in q if cost(x)<cost(b)]
        if mode=='Walk' and random.random()<0.2: b = random.choice(q)
        elif better: b = random.choice(better) if mode=='Walk' else min(better,key=cost)
        elif mode=='Restart': b = start()
        elif mode=='Walk': b = random.choice(q)
        else: break
    return 'Failure'

for mode in ['Hill','Walk','Restart']:
    print(mode, hill(mode))

# ==========================================================
# Q07_8Puzzle_Beam
# ==========================================================
start = tuple(map(int,input('Initial board (0 for blank): ').split()))
goal = tuple(map(int,input('Goal board: ').split()))
if sorted(start)!=list(range(9)) or sorted(goal)!=list(range(9)):
    raise SystemExit('Enter each number 0 to 8 once')
pos = {v:i for i,v in enumerate(goal)}

def moves(s):
    i = s.index(0)
    for j in range(9):
        if abs(i//3-j//3)+abs(i%3-j%3)==1:
            b = list(s)
            b[i],b[j] = b[j],b[i]
            yield tuple(b)

def h(s):
    return sum(abs(i//3-pos[v]//3)+abs(i%3-pos[v]%3)
               for i,v in enumerate(s) if v)

def beam(k):
    paths = [[start]]
    seen = {start}
    for i in range(101):
        for p in paths:
            if p[-1]==goal: return i,p
        q = []
        for p in paths:
            for s in moves(p[-1]):
                if s not in seen:
                    q.append(p+[s])
                    seen.add(s)
        if not q: return i,None
        paths = sorted(q,key=lambda p:h(p[-1]))[:k]
    return 100,None

print('Initial:',start,'Goal:',goal)
k = int(input('Beam width: '))
if k<1: raise SystemExit('Enter a positive beam width')
i,p = beam(k)
print('Iterations:',i,'Path:',p or 'Failure')

# ==========================================================
# Q08_NQueens_Genetic
# ==========================================================
import random
n = int(input('Number of queens: '))
if n<1: raise SystemExit('Enter a positive number')

def cost(b):
    return sum(b[i]==b[j] or abs(b[i]-b[j])==j-i
               for i in range(n) for j in range(i+1,n))

def ga():
    pop = [random.sample(range(n),n) for _ in range(50)]
    history = []
    print('Initial:',min(pop,key=cost), 'Goal: 0 conflicts')
    for i in range(1001):
        pop.sort(key=cost)
        best = pop[0]
        if not history or history[-1]!=best: history.append(best[:])
        if cost(best)==0: return i,history
        if i==1000: break
        new = pop[:2]+[random.sample(range(n),n) for _ in range(5)]
        while len(new)<50:
            a,b = random.sample(pop[:10],2)
            k = random.randrange(1,n)
            child = a[:k]+[x for x in b if x not in a[:k]]
            if random.random()<0.4:
                x,y = random.sample(range(n),2)
                child[x],child[y] = child[y],child[x]
            new.append(child)
        pop = new
    return i,None

i,path = ga()
print('Iterations:',i,'Best-state history:',path or 'Failure')

# ==========================================================
# Q09_TicTacToe_Minimax
# ==========================================================
b = [' ']*9
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def win(p):
    return any(b[i]==b[j]==b[k]==p for i,j,k in wins)

def minimax(turn):
    if win('O'): return 1,-1
    if win('X'): return -1,-1
    if ' ' not in b: return 0,-1
    best,move = (-2 if turn=='O' else 2),-1
    for i in range(9):
        if b[i]!=' ': continue
        b[i] = turn
        s = minimax('X' if turn=='O' else 'O')[0]
        b[i] = ' '
        if (turn=='O' and s>best) or (turn=='X' and s<best):
            best,move = s,i
    return best,move

def show():
    for i in range(0,9,3): print('|'.join(b[i:i+3]))

while ' ' in b:
    i = int(input('X position (1-9): '))-1
    if not 0<=i<9 or b[i]!=' ': continue
    b[i] = 'X'
    show()
    if win('X') or ' ' not in b: break
    b[minimax('O')[1]] = 'O'
    show()
    if win('O'): break
print('Win' if win('X') else 'Lose' if win('O') else 'Draw')

# ==========================================================
# Q10_8Puzzle_Minimax
# ==========================================================
start = tuple(map(int,input('Initial board (0 for blank): ').split()))
goal = tuple(map(int,input('Goal board: ').split()))
if sorted(start)!=list(range(9)) or sorted(goal)!=list(range(9)):
    raise SystemExit('Enter each number 0 to 8 once')
pos = {v:i for i,v in enumerate(goal)}

def moves(s):
    i = s.index(0)
    for j in range(9):
        if abs(i//3-j//3)+abs(i%3-j%3)==1:
            b = list(s)
            b[i],b[j] = b[j],b[i]
            yield tuple(b)

def minimax(p,d):
    if p[-1]==goal: return p
    h = sum(abs(i//3-pos[v]//3)+abs(i%3-pos[v]%3)
            for i,v in enumerate(p[-1]) if v)
    if h>d: return None
    best = None
    for s in moves(p[-1]):
        if s not in p:
            r = minimax(p+[s],d-1)
            if r and (best is None or len(r)<len(best)): best = r
    return best

v = [pos[x] for x in start if x]
if sum(v[i]>v[j] for i in range(8) for j in range(i+1,8))%2:
    print('Unsolvable')
else:
    for d in range(32):
        p = minimax([start],d)
        if p:
            print('Moves:',len(p)-1,'Path:',p)
            break

# ==========================================================
# Q11_TicTacToe_AlphaBeta
# ==========================================================
b = [' ']*9
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def win(p):
    return any(b[i]==b[j]==b[k]==p for i,j,k in wins)

def minimax(turn,a,beta):
    if win('O'): return 1,-1
    if win('X'): return -1,-1
    if ' ' not in b: return 0,-1
    best,move = (-2 if turn=='O' else 2),-1
    for i in range(9):
        if b[i]!=' ': continue
        b[i] = turn
        s = minimax('X' if turn=='O' else 'O',a,beta)[0]
        b[i] = ' '
        if turn=='O':
            if s>best: best,move = s,i
            a = max(a,best)
        else:
            if s<best: best,move = s,i
            beta = min(beta,best)
        if a>=beta: break
    return best,move

def show():
    for i in range(0,9,3): print('|'.join(b[i:i+3]))

while ' ' in b:
    i = int(input('X position (1-9): '))-1
    if not 0<=i<9 or b[i]!=' ': continue
    b[i] = 'X'
    show()
    if win('X') or ' ' not in b: break
    b[minimax('O',-2,2)[1]] = 'O'
    show()
    if win('O'): break
print('Win' if win('X') else 'Lose' if win('O') else 'Draw')

# ==========================================================
# Q12_Wumpus_World
# ==========================================================
n = int(input('Grid size: '))
start = tuple(map(int,input('Start row col: ').split()))
gold = tuple(map(int,input('Gold row col: ').split()))
wumpus = tuple(map(int,input('Wumpus row col: ').split()))
pits = [tuple(map(int,input('Pit row col: ').split()))
        for _ in range(int(input('Number of pits: ')))]
if any(not (0<=x<n and 0<=y<n) for x,y in [start,gold,wumpus]+pits):
    raise SystemExit('Coordinates must be inside grid')
if start==wumpus or start in pits:
    raise SystemExit('Start is unsafe')
q = [[start]]
seen = {start}

while q:
    p = q.pop(0)
    x,y = p[-1]
    if (x,y)==gold:
        print('Path:',p,'Gold found!')
        break
    for a,b in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
        s = (a,b)
        if 0<=a<n and 0<=b<n and s not in seen and s!=wumpus and s not in pits:
            seen.add(s)
            q.append(p+[s])
else:
    print('No safe path; explored:', seen)

# ==========================================================
# Q13_Fuzzy_Washing
# ==========================================================
d = float(input('Dirt (0-10): '))
c = float(input('Clothes (0-10): '))

def fuzzy(x):
    return [max(0,1-x/5),max(0,1-abs(x-5)/5),max(0,(x-5)/5)]

if 0<=d<=10 and 0<=c<=10:
    D,C = fuzzy(d),fuzzy(c)
    rules = [[10,20,30],[20,30,40],[30,40,50]]
    num = den = 0
    for i in range(3):
        for j in range(3):
            w = min(D[i],C[j])
            num += w*rules[i][j]
            den += w
    print('Washing time:',round(num/den,2),'minutes')
else:
    print('Enter values from 0 to 10')
