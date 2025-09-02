This script takes data from a csv file and sums some of the contents before saving it to a database.

The data (test_data.csv) is made by hand for this excersise, and contains the columns "color", "value", "date". 
The colors is either red, yellow or green.
The values are positive intergers between 1 and 10. 

The script sums the values for each color. 

The script is made with the assumption that the csv-file will grow larger with more records, and that each time the script is rune the new sum of the colors is recorded in the database.
