import matplotlib.pyplot as plt

def main():
	# Sample data
	x = [1, 2, 3, 4, 5]
	y = [2 * val for val in x]  # Make sure y has the same length as x

	# Create a plot
	plt.plot(x, y)

	# Add labels and title
	plt.xlabel('X-axis')
	plt.ylabel('Y-axis')
	plt.title('Simple Plot')

	# Show the plot
	plt.show()
	

main()
