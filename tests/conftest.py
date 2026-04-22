import os
import sys

project_dir = os.path.join((os.path.dirname(__file__)), '..')
print(project_dir)
sys.path.insert(0, project_dir)
print(sys.path)