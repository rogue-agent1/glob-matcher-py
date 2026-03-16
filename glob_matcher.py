#!/usr/bin/env python3
"""Glob pattern matcher with * and ? wildcards."""
def glob_match(pattern,text):
    dp=[[False]*(len(text)+1) for _ in range(len(pattern)+1)]
    dp[0][0]=True
    for i in range(1,len(pattern)+1):
        if pattern[i-1]=="*":dp[i][0]=dp[i-1][0]
    for i in range(1,len(pattern)+1):
        for j in range(1,len(text)+1):
            if pattern[i-1]=="*":dp[i][j]=dp[i-1][j] or dp[i][j-1]
            elif pattern[i-1]=="?" or pattern[i-1]==text[j-1]:dp[i][j]=dp[i-1][j-1]
    return dp[len(pattern)][len(text)]
