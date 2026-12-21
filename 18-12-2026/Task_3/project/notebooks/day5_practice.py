#!/usr/bin/env python
# coding: utf-8

# In[ ]:





# # Python Training – Day 5
# 
# ## Terminal, VS Code and Jupyter Practice
# 
# ### Timeit Performance Comparison

# 

# In[1]:


numbers = list(range(10000))

def using_for_loop():
    result = []
    for n in numbers:
        result.append(n * n)
    return result

# List comprehension timing
get_ipython().run_line_magic('timeit', '[n * n for n in numbers]')

# For loop timing
get_ipython().run_line_magic('timeit', 'using_for_loop()')


# In[ ]:





# ## When to Use Jupyter Notebook vs Python File
# 
# 1. Jupyter Notebook is useful for data analysis and experimentation.
# 2. It allows us to execute code cell by cell.
# 3. Python (.py) files are useful for developing applications and scripts.
# 4. Python files are better for reusable and production-ready programs.

# 
