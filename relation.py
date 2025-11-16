#!/usr/bin/env python3
import sys
from copy import deepcopy


def getmatrix():
    m = []
    print('5x5 관계행렬 입력 (공백으로 열 구분)')
    for i in range(5):
        m.append([int(n) for n in input('> ').split()])
    return m


def showmatrix(m):
    for row in m:
        print(' '.join((str(n) for n in row)))


def matmul(a, b):
    m = [[0 for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            for k in range(5):
                m[i][j] |= int(a[i][k] and b[k][j])
    return m


def matpow(m, n):  # m^n
    if n == 1:
        return m
    if n % 2 == 0:
        t = matpow(m, n // 2)
        return matmul(t, t)
    else:
        t = matpow(m, n - 1)
        return matmul(t, m)


# 관계 판별

# 반사관계
def is_reflexive(m):
    for i in range(5):
        if m[i][i] != 1:
            return False
    return True


# 대칭관계
def is_symmetric(m):
    for i in range(5):
        for j in range(i + 1, 5):
            if m[i][j] != m[j][i]:
                return False
    return True


# 추이관계
def is_transitive(m):
    n = matpow(m, 5)
    for i in range(5):
        for j in range(5):
            if n[i][j] > 0 and m[i][j] == 0:
                return False
    return True


# 동치관계
def is_equivalence(m):
    return is_reflexive(m) and \
            is_symmetric(m) and \
            is_transitive(m)


# 동치류 출력
def show_equivalence_class(m):
    for i, row in enumerate(m):
        print(f'{i+1}의 동치류: [', end='')
        print(' '.join([str(j + 1) for j in range(5) if row[j] > 0]), end='')
        print(']')


# 폐포

# 반사폐포
def reflexive_closure(m):
    m = deepcopy(m)
    for i in range(5):
        m[i][i] = 1
    return m


# 대칭폐포
def symmetric_closure(m):
    m = deepcopy(m)
    for i in range(5):
        for j in range(i + 1, 5):
            if m[i][j] > 0 or m[j][i] > 0:
                m[i][j] = m[j][i] = 1
    return m


# 추이폐포
def transitive_closure(m):
    r = m
    n = m
    for k in range(5):
        n = matmul(n, m)
        for i in range(5):
            for j in range(5):
                r[i][j] |= n[i][j]
    return r


def main():
    m = getmatrix()
    print('입력한 행렬:')
    showmatrix(m)
    print()
    tests = [
        {'name': '반사', 'testfn': is_reflexive, 'clo': reflexive_closure},
        {'name': '대칭', 'testfn': is_symmetric, 'clo': symmetric_closure},
        {'name': '추이', 'testfn': is_transitive, 'clo': transitive_closure}
    ]
    results = []

    for test in tests:
        res = test['testfn'](m)
        results.append(res)
        print(f'{test['name']}관계: {'O' if res else 'X'}')

    if is_equivalence(m):
        print('관계가 동치관계')
        show_equivalence_class(m)
    else:
        print('관계가 동치관계가 아님')

    if not (results[0] and results[1] and results[2]):
        print('\n\n# 폐포 구하기')
        print('원래 행렬:')
        showmatrix(m)
        for i, test in enumerate(tests):
            if results[i]:
                continue
            n = test['clo'](m)
            print(f'{test['name']}폐포:')
            showmatrix(n)
            if is_equivalence(n):
                print('폐포가 동치관계')
                show_equivalence_class(n)
            else:
                print('폐포가 동치관계가 아님')


if __name__ == '__main__':
    main()
