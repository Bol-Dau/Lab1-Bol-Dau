#!/bin/bash

# 1. Check and create Archive directory if it doesn't exist
if [ ! -d "archive" ]; then
    mkdir archive
    echo "The drectory $directory has successfully been created."
fi

# 2. Find all CSV files in directory that we are in
csv_files=$(ls *.csv 2>/dev/null)

# If there's no csv file found, exit without an error
if [ -z "$csv_files" ]; then
    exit 0
fi

# 3. Create a loop that will go through all the csv files
for file in $csv_files
do
    # Create a timestamp which will be helpful in renaming the csv file beofre archiving
    timestamp=$(date +"%Y%m%d-%H%M%S")

    # Extract the different names from the file
    base_name="${file%.csv}"

    # Defien a new file name that has the time stamp in it
    new_name="${base_name}-${timestamp}.csv"

    # Log action: Append the different file contents into organizer.log
    echo "-----------------------------------------" >> organizer.log
    echo "Archived $file as $new_name on $timestamp" >> organizer.log
    echo "--- File Content Start ---" >> organizer.log
    cat "$file" >> organizer.log
    echo "--- File Content End ---" >> organizer.log
    echo "" >> organizer.log
    echo "Your archive details and file contents have successfully been recorded in the file organizer.log" 

    # Move and rename into archive folder
    mv "$file" "archive/$new_name"
    echo "Archiving process has successfully been completed."
    echo " "
done

