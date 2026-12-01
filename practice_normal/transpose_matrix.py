matrix = [
    [1, 2, 3,8],
    [4, 5, 6,7],
    [7, 8, 9,0]
]

transpose = [[matrix[r][col] for r in range(len(matrix))] for col in range(len(matrix[0]))]#

# print(transpose)

rotated = [row[::-1] for row in transpose]

for row in rotated:
    print(rotated)

    
"""in simpler way
# st = []
# for col in range(len(matrix[0])):
#     inner_st = []
#     for r in range(len(matrix)):
#         inner_st.append(matrix[r][col])
#     st.append(inner_st)

# rot = []
# for row in st:
#     rot.append(row[::-1])

# print(rot)
"""