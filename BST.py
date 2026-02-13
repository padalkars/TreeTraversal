class Tree():
	def __init__(self, value):
		self.left = None
		self.right = None
		self.value = value
		
	
class BST(Tree):
	def __init__(self, arr):
		self.arr = arr #Initialize the array
	
	def create_tree(self, root, value):
		if(root == None):
			root = Tree(value) #Initialize a root object
			
			return root
			
		if(value<=root.value):
			#Go to left
			root.left = self.create_tree(root.left, value)
		
		if(value > root.value):
			#Go to right
			root.right = self.create_tree(root.right, value)
			
		return root
					
	def inOrder(self, root):
		if(root):
			self.inOrder(root.left)
			print(root.value)
			self.inOrder(root.right)
	
	def preOrder(self, root):
		if(root):
			print(root.value)
			self.preOrder(root.left)
			self.preOrder(root.right)
			
	def postOrder(self, root):
		if(root):
			self.postOrder(root.left)
			self.postOrder(root.right)
			print(root.value)
	
	def get_height(self, root):
		if(not root):
			return 0
			
		left_height = 1 + self.get_height(root.left)
		right_height = 1 + self.get_height(root.right)
		
		return max(left_height, right_height)
	
	def level_order_traversal(self,root, h):
		if(not root):
			return None
		
		if(h==1):
			return f"{root.value}"
		
		left = self.level_order_traversal(root.left, h-1)
		right = self.level_order_traversal(root.right, h-1)

		return f"{left}--{right}"


	def levelOrder(self, root):
		height_of_tree = self.get_height(root)
		for h in range(1,height_of_tree+1):
			current_level = self.level_order_traversal(root, h)
			print(f"Level {h}")
			print(current_level)
			
	
	def driver(self):
		#Insert nodes at the respective positions in the tree
		root=None
		for value in self.arr:
			root = self.create_tree(root, value)
		
		#Inorder Traversal
		print("In-order traversal")
		self.inOrder(root)
		
		print("Pre-order traversal")
		self.preOrder(root)
		
		print("Post-order traversal")
		self.postOrder(root)

		print("Level-order traversal")
		self.levelOrder(root)


#Start
n = int(input("Enter the number of entries in the array:- "))
arr = list(map(int, input().split()))

arr = arr[:n]

#Create the object of BST and call the driver
bst_obj = BST(arr)
bst_obj.driver()
		
