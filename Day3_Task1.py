import numpy as np 
#1. Create marks array (4 students x 3 subjects) and inspect attributes
marks = np.array([[70, 80, 90],
[60, 75, 85],
[88, 92, 79],
[55, 65, 70]])
print(f"Shape : {marks.shape}")
print(f"Data type : {marks.dtype}")
print(f" Size : {marks.size}")
# 2. Slice first two students (rows 0:2) and last subject (column -1 or 2:3)
print(" \n First two students last subject(1D): ",marks[0:2,-1])
print("\n First two students last subject(2D):",marks[0:2,-1:])
# 3. Student averages (axis=1) and Subject averages (axis=0)
student_avg=np.round(marks.mean(axis=1),2)
subject_avg=np.round(marks.mean(axis=0),2)
print(f" Student average : {student_avg}")
print(f"subject average : {subject_avg}")
# 4. Broadcasting: add 5 grace marks to every value
grace_marks=marks+5
print("\nWith 5 grace marks:\n", grace_marks)
print("\n After grace marks : ")
print(" Student average after grace marks :",np.round(grace_marks.mean(axis=1),2))
print("Subject average after grace marks :",np.round(grace_marks.mean(axis=0),2))
# 5. Weighted scores using np.dot (or @) with weights [0.3, 0.3, 0.4]:
weights=np.array([0.3,0.3,0.4])
weighted_scores=np.dot(marks,weights)
print("\n Weighted Score: ",weighted_scores)
# 6. Reshape np.arange(12) to 3x4
re=marks.reshape(3,4)
print("Marks reshaped into 3x4 : " ,re)
reshaped_12 = np.arange(12).reshape(3,4)
print("\nReshaped 3x4:\n", reshaped_12)
import numpy as np

arr_24 = np.arange(24).reshape(2, 3, 4)

for i, slice_2d in enumerate(arr_24):
    print(f"Slice along axis 0 [{i}] shape: {slice_2d.shape}")