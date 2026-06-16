# grader_logic.py
import pandas as pd

class StudentGrader:

    def __init__(self, filename):
        #load student grades from a CSV file into a pandas DataFrame
        self.df = pd.read_csv(filename)

        #sort students alphabetically by name to make outputs consistent and readable
        self.df = self.df.sort_values(by="Name")

        #calculate the average score for each student across Math, English, and Science
        #this creates a new column "Average" in the DataFrame
        self.df["Average"] = self.df[
            ["Math", "English", "Science"]
        ].mean(axis=1)

        #determine the class-wide passing grade dynamically
        #here, the passing grade is set to the class average
        #so students above or equal to it pass, below fail
        self.passing_grade = self.df["Average"].mean()

        #determine pass/fail status for each student 
        #lambda function is applied to each students average
        self.df["Status"] = self.df["Average"].apply(
            lambda x: "Pass" if x >= self.passing_grade else "Fail"
        )

    def class_average(self):
        #return the overall class average rounded to 2 decimal places
        return round(self.df["Average"].mean(), 2)

    def highest_student(self):
        #find the student with the highest average using pandas
        #pandas.DataFrame.idxmax() returns the index of the maximum value in the column
        #then .loc fetches the full row corresponding to that index
        #useful because it quickly identifies the top performer without looping manually
    #reference: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.idxmax.html
        return self.df.loc[self.df["Average"].idxmax()]

    def lowest_student(self):
        #find the student with the lowest average
        #idxmin() returns the index of the min value, then loc fetches the full row
        return self.df.loc[self.df["Average"].idxmin()]

    def passing_students(self):
        #return a DataFrame containing only students who passed
        return self.df[self.df["Status"] == "Pass"]

    def failing_students(self):
        #return a DataFrame containing only students who failed
        return self.df[self.df["Status"] == "Fail"]
    
     #return the full DataFrame of all students, their averages, and status
    def all_students(self):
        return self.df
