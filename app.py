from flask import Flask, request, jsonify

import os

ALL_DB_FOLDER = "ALL_DB_FOLDER"

from datetime import datetime

import shutil

aam = Flask(__name__)


import random
from datetime import datetime, timedelta


@aam.route("/create_table", methods=["POST"])
def create_table():

    # Read JSON data
    data = request.json

    # Get values
    database_name = data["database_name"]
    table_name = data["table_name"]
    columns = data["columns"]

    # Database path
    database_path = os.path.join("ALL_DB_FOLDER", database_name)

    # Check database exists
    if not os.path.exists(database_path):
        return jsonify({
            "message": "Database not found"
        }), 404

    # Tables folder
    tables_folder = os.path.join(database_path, "tables")

    # Columns folder
    columns_folder = os.path.join(database_path, "columns")

    # Table file
    table_file = os.path.join(
        tables_folder,
        table_name + ".txt"
    )

    # Columns file
    columns_file = os.path.join(
        columns_folder,
        table_name + "_columns.txt"
    )

    # Check if table already exists
    if os.path.exists(table_file):
        return jsonify({
            "message": "Table already exists"
        }), 400

    # Create empty table file
    open(table_file, "w").close()

    # Save columns
    with open(columns_file, "w") as file:
        file.write(",".join(columns))

    return jsonify({
        "message": "Table created successfully",
        "database_name": database_name,
        "table_name": table_name,
        "columns": columns
    }), 201




# API to get all ALL_DB_FOLDER
# Ye API ALL_DB_FOLDER folder ke andar jitne bhi ALL_DB_FOLDER hain unki list return karegi.
#agr koi get_database url hit kare jo GET se aayi ho tb uske niche vala function start kro
@aam.route("/get_databases", methods=["GET"])
def get_databases():

    # Root ALL_DB_FOLDER folder
    # Yahi folder hai jiske andar saare ALL_DB_FOLDER bane hue hain.
    folder_path = "ALL_DB_FOLDER"

    # Check if ALL_DB_FOLDER folder exists
    # Agar ALL_DB_FOLDER folder hi nahi hai to message return karo.
    if not os.path.exists(folder_path):
        return jsonify({
            "message": "Databases folder does not exist"
        })

    # Empty list to store database names
    # Is list me saare database ke names store honge.
    database_list = []

    # Read all items inside ALL_DB_FOLDER folder
    for item in os.listdir(folder_path):

        # Complete path of the item
        item_path = folder_path + "/" + item

        # Check if the item is a folder
        # Sirf folders hi ALL_DB_FOLDER hain.
        if os.path.isdir(item_path):
            database_list.append(item)

    # Return total count and database names
    return jsonify({
        "total_databases": len(database_list),
        "ALL_DB_FOLDER": database_list
    })








# Create an API with the URL "/delete_database"
# "/delete_database" naam ki API banayi gayi hai.

# This API will accept only DELETE requests.
# Ye API sirf DELETE request ko accept karegi.

@aam.route("/delete_database", methods=["DELETE"])
def delete_database():

    # Read the JSON data sent from Postman.
    # Postman se bheja gaya JSON data read karo.
    data = request.json
    print(data, type(data))
    # Get the list of database names from the JSON.
    # JSON se database_names ki list nikalo.
    #
    # Example JSON:
    # {
    #     "database_names": ["school", "college", "restaurant"]=
    # }
    database_names = data["database_names"]
    if not isinstance(database_names, list):
        return jsonify({
            "message": "database_names must be a list"
        }), 400
    # Create an empty list to store successfully deleted databases.
    # Successfully delete hone wale databases ke naam is list me store honge.
    deleted = []
    print(deleted)
    # Create an empty list to store databases that do not exist.
    # Jo database nahi milenge unke naam is list me store honge.
    not_found = []

    # Loop through each database name in the list.
    # database_names list ke har database par ek-ek karke loop chalega.
    for database_name in database_names:

        # Create the folder path of the database.
        # Database folder ka path banao.
        #
        # Example:
        # database_name = "school"
        # path = "databases/school"
        path = "ALL_DB_FOLDER/" + database_name

        # Check whether the database folder exists.
        # Check karo ki database ka folder exist karta hai ya nahi.
        if os.path.exists(path):

            # Delete the complete database folder along with all files and subfolders.
            # Pura database folder uske andar ki files aur folders ke saath delete kar do.
            shutil.rmtree(path)

            # Add the database name to the deleted list.
            # Deleted database ka naam deleted list me add karo.
            deleted.append(database_name)


        else:
            # If the database does not exist,
            # add its name to the not_found list.
            #
            # Agar database nahi mila,
            # to uska naam not_found list me add karo.
            not_found.append(database_name)

    # Return the final response in JSON format.
    # Final result JSON format me return karo.
    return jsonify({

        # List of databases that were deleted successfully.
        # Jo databases successfully delete hue unki list.
        "deleted_databases": deleted,

        # List of databases that were not found.
        # Jo databases nahi mile unki list.
        "not_found_databases": not_found
    })


@aam.route("/insert_data", methods=["POST"])
def insert_data():

    # Read JSON data
    data = request.json

    # Get database name
    database_name = data["database_name"]

    # Get table name
    table_name = data["table_name"]

    # Get row
    row = data["row"]

    # Table path
    table_path = os.path.join(
        ALL_DB_FOLDER,
        database_name,
        "tables",
        table_name + ".txt"
    )

    # Check table exists
    if not os.path.exists(table_path):
        return jsonify({
            "message": "Table does not exist"
        }), 404

    # Insert row
    with open(table_path, "a") as file:
        file.write(",".join(row))
        file.write("\n")

    return jsonify({
        "message": "Data inserted successfully"
    }), 200



# API to search a row from an existing table.
# Ye API kisi existing table me column number aur search term ke basis par row search karti hai.

@aam.route("/search_row", methods=["POST"])
def search_row():

    # Read JSON data sent from Postman.
    # Postman se bheja gaya JSON data read karo.
    data = request.json

    # Get database name from JSON.
    # JSON me se database_name nikalo.
    database_name = data["database_name"]

    # Get table name from JSON.
    # JSON me se table_name nikalo.
    table_name = data["table_name"]

    # Get column number from JSON.
    # Kis column me search karna hai.
    column_number = data["column_number"]

    # Get search term from JSON.
    # Kis value ko search karna hai.
    search_term = data["search_term"]

    # Create table file path.
    # Example:
    # ALL_DB_FOLDER/movies_DB/tables/EC2_launches.txt
    table_path = "ALL_DB_FOLDER/" + database_name + "/tables/" + table_name + ".txt"

    # Check whether table exists.
    # Agar table nahi mili to error return karo.
    if not os.path.exists(table_path):
        return jsonify({
            "message": "Table does not exist"
        }), 404

    # Open the table file in read mode.
    # File ko read karne ke liye open karte hain.
    file = open(table_path, "r")

    # Read all lines from the file.
    # File ki saari lines list ke form me aa jayengi.
    lines = file.readlines()

    # Close the file.
    file.close()

    # Skip the first line because it contains column names.
    # Pehli line header hoti hai isliye usko skip karte hain.
    for line in lines[1:]:

        # Remove newline and split by comma.
        # Row ko comma ke basis par columns me convert karo.
        columns = line.strip().split(",")

        # Check if the search term matches the given column.
        # Agar given column me search term mil gaya to row return karo.
        if columns[column_number] == search_term:

            return jsonify({
                "row": columns
            }), 200

    # If no matching row is found.
    # Agar data nahi mila to message return karo.
    return jsonify({
        "message": "Data not found"
    }), 404








@aam.route("/delete_table", methods=["DELETE"])
def delete_table():

    # Read JSON data sent from Postman
    # Postman se bheja gaya JSON data read karo
    data = request.json

    # Get database name from JSON
    # JSON se database ka naam nikalo
    database_name = data["database_name"]

    # Get table name from JSON
    # JSON se table ka naam nikalo
    table_name = data["table_name"]

    # Create database folder path
    # Database folder ka path banao
    # Example: ALL_DB_FOLDER/movies_DB
    database_path = "ALL_DB_FOLDER/" + database_name

    # Check if database exists
    # Check karo ki database folder exist karta hai ya nahi
    if not os.path.exists(database_path):
        return jsonify({
            "message": "Database does not exist"
        }), 404

    # Create complete table path
    # Table file ka complete path banao
    # Example: ALL_DB_FOLDER/movies_DB/tables/Bill.txt
    table_path = database_path + "/tables/" + table_name + ".txt"

    # Check if table exists
    # Check karo ki table file exist karti hai ya nahi
    if not os.path.exists(table_path):
        return jsonify({
            "message": "Table does not exist"
        }), 404

    # Delete table file
    # Table file ko delete karo
    os.remove(table_path)

    # Return success response
    # Success response bhejo
    return jsonify({
        "message": "Table deleted successfully"
    }), 200








# Backup Database API
@aam.route("/backup_database", methods=["POST"])
def backup_database():

    # Read JSON data sent from Postman.
    # Postman se user jo JSON bhejta hai usko read karte hain.
    data = request.json

    # Get the database name from the request.
    # Request me se database ka naam nikal rahe hain.
    database_name = data["database_name"]

    # Get the backup location from the request.
    # Request me se backup save karne ki location nikal rahe hain.
    backup_location = data["backup_location"]

    # Create the database folder path.
    # Database folder ka path bana rahe hain.
    # Example:
    # ALL_DB_FOLDER/movies_DB
    database_path = os.path.join("ALL_DB_FOLDER", database_name)

    # Check whether the database folder exists.
    # Check kar rahe hain ki database folder exist karta hai ya nahi.
    if not os.path.exists(database_path):
        return jsonify({
            "message": "Database does not exist."
        }), 404

    # Check whether the backup location exists.
    # Check kar rahe hain ki user ne jo backup location di hai wo OS me exist karti hai ya nahi.
    if not os.path.exists(backup_location):
        return jsonify({
            "message": "Backup location does not exist."
        }), 404

    # Get the current date and time.
    # Current date aur time le rahe hain taaki har backup ka naam unique ho.
    current_time = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Create the zip file name.
    # Zip file ka naam bana rahe hain.
    # Example:
    # Aws_DB_20260713_153015
    zip_name = database_name + "_" + current_time

    # Create the complete path where the zip file will be saved.
    # Zip file kis location par save hogi uska complete path bana rahe hain.
    zip_path = os.path.join(backup_location, zip_name)

    # Create the zip archive of the database folder.
    # Database folder ka zip backup bana rahe hain.
    shutil.make_archive(
        zip_path,              # Name and location of zip file (without .zip)
        "zip",                 # Archive format
        root_dir="ALL_DB_FOLDER",   # Parent folder
        base_dir=database_name      # Folder to backup
    )

    # Return success response.
    # Client ko success message bhej rahe hain.
    return jsonify({
        "message": "Database backup created successfully.",
        "backup_file": zip_path + ".zip"
    }), 200





@aam.route("/restore_database", methods=["POST"])
def restore_database():

    # Read JSON data sent from Postman.
    # Postman se JSON data read kar rahe hain.
    data = request.json

    # Get backup file path.
    # Backup zip file ka path le rahe hain.
    backup_file = data["backup_file"]

    # Get new database name.
    # User se naya database name le rahe hain.
    new_database_name = data["new_database_name"]

    # Check whether backup zip file exists.
    # Check kar rahe hain zip file exist karti hai ya nahi.
    if not os.path.isfile(backup_file):
        return jsonify({
            "message": "Backup file does not exist."
        }), 404

    # Database will always be restored inside ALL_DB_FOLDER.
    # Database hamesha ALL_DB_FOLDER ke andar restore hoga.
    restore_location = "ALL_DB_FOLDER"

    # Check whether ALL_DB_FOLDER exists.
    # Check kar rahe hain ALL_DB_FOLDER exist karta hai ya nahi.
    if not os.path.exists(restore_location):
        return jsonify({
            "message": "Restore location does not exist."
        }), 404

    # Check whether the new database name already exists.
    # Check kar rahe hain new database name pehle se to nahi hai.
    new_database_path = os.path.join(
        restore_location,
        new_database_name
    )

#iska kaam hai duplicate database banne se rokna
    if os.path.exists(new_database_path):
        return jsonify({
            "message": "Database with this name already exists."
        }), 400

    # Create a temporary folder.
    # Temporary folder bana rahe hain.
    temp_folder = "temp_restore"

    if os.path.exists(temp_folder):
        shutil.rmtree(temp_folder)

    os.makedirs(temp_folder)

    # Extract the backup zip into temporary folder.
    # Backup zip ko temporary folder me extract kar rahe hain.
    shutil.unpack_archive(
        backup_file,
        temp_folder
    )

    # Get list of extracted folders.
    # Temporary folder ke andar jo folder extract hua usko le rahe hain.
    extracted_folders = os.listdir(temp_folder)

    # Get original database folder name.
    # Original database folder ka naam le rahe hain.
    original_database_name = extracted_folders[0]

    # Create original folder path.
    # Original database folder ka path bana rahe hain.
    original_path = os.path.join(
        temp_folder,
        original_database_name
    )

    # Create destination path.
    # Final restore path bana rahe hain.
    destination_path = os.path.join(
        restore_location,
        new_database_name
    )

    # Move the folder and rename it.
    # Folder ko ALL_DB_FOLDER me move karke rename kar rahe hain.
    shutil.move(
        original_path,
        destination_path
    )

    # Delete temporary folder.
    # Temporary folder delete kar rahe hain.
    shutil.rmtree(temp_folder)

    # Return success response.
    # Success response bhej rahe hain.
    return jsonify({
        "message": "Database restored successfully.",
        "database_name": new_database_name
    }), 200




@aam.route("/get_table_data", methods=["GET"])
def get_table_data():

    database_name = request.args.get("database_name")
    table_name = request.args.get("table_name")

    file_path = f"ALL_DB_FOLDER/{database_name}/tables/{table_name}.txt"

    if not os.path.exists(file_path):
        return jsonify({
            "message": "Table data not found"
        }), 404

    with open(file_path, "r") as file:
        data = file.read()

    return jsonify({
        "database": database_name,
        "table": table_name,
        "data": data
    })








if __name__ == "__main__":       #kaise run krenge to ye clear hoga concept



    aam.run(debug=True)
