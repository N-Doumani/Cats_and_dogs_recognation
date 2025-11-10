import pydot

# Load the dot file
(graph,) = pydot.graph_from_dot_file(r'C:\Users\Nour\Desktop\python\M-L\Dogs_vs_cats\dog_vscat_tree.dot')

# Save as a jpg file
graph.write_jpg("dog_vscat_tree.jpg")
