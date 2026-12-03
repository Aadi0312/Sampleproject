#!/usr/bin/env python
# coding: utf-8

# In[1]:


def loop_squares(n=10000):
    result = []
    for i in range(n):
        result.append(i * i)
    return result

def comp_squares(n=10000):
    return [i * i for i in range(n)]

get_ipython().run_line_magic('timeit', 'loop_squares()')
get_ipython().run_line_magic('timeit', 'comp_squares()')

