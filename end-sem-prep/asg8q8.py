import numpy as np

def analyze_marks():
    # Generate a 5x5 matrix of random marks between 40 and 100 (inclusive)
    marks = np.random.randint(40, 101, size=(5, 5))
    print("Original Marks Matrix (5 Students x 5 Subjects):\n", marks)

    # a. Total marks obtained by each student (row-wise -> axis=1)
    student_totals = np.sum(marks, axis=1)

    # b. Average marks of each student row-wise
    student_averages = np.mean(marks, axis=1)

    # c. Average marks obtained in each subject column-wise (axis=0)
    subject_averages = np.mean(marks, axis=0)
    subject_totals = np.sum(marks, axis=0)

    # d. Identify the student with the highest total marks
    top_student_idx = int(np.argmax(student_totals))
    top_student = "Student " + str(top_student_idx + 1)
    top_student_total = int(student_totals[top_student_idx])

    # e. Identify the subject with the highest average marks
    top_subject_idx = int(np.argmax(subject_averages))
    top_subject = "Subject " + str(top_subject_idx + 1)
    top_subject_avg = round(float(subject_averages[top_subject_idx]), 2)

    # f. Create a new 6x6 matrix by adding:
    #    - student-wise totals as an additional column
    #    - subject-wise totals as an additional row (with grand total at bottom-right)
    with_student_totals = np.column_stack((marks, student_totals))
    grand_total = np.sum(student_totals)
    last_row = np.append(subject_totals, grand_total)
    final_matrix = np.vstack((with_student_totals, last_row))

    print("\na. Student-wise Totals:", student_totals)
    print("b. Student-wise Averages:", np.round(student_averages, 2))
    print("c. Subject-wise Averages:", np.round(subject_averages, 2))

    # g. Return the final modified matrix and highest-performing details in a dictionary
    result = {
        "Final Matrix": final_matrix,
        "Top Student": top_student,
        "Top Student Total": top_student_total,
        "Top Subject": top_subject,
        "Top Subject Average": top_subject_avg
    }
    return result

# Run the analysis and display the returned dictionary outside the function
output = analyze_marks()

print("\n--- Returned Dictionary ---")
print("Top Student:", output["Top Student"], "(Total:", output["Top Student Total"], ")")
print("Top Subject:", output["Top Subject"], "(Average:", output["Top Subject Average"], ")")
print("\nFinal 6x6 Matrix (Last column = Student Totals, Last row = Subject Totals):\n",
      output["Final Matrix"])