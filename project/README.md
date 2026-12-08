# Project A: Bulk Folder Structure Generator
Student: Vahora Safura Sohelbhai
Enrollment: 2404350300

## Features
- Reads folder plan from JSON and Excel
- Validates folder names and paths
- Shows dry-run preview before creation
- Does not overwrite existing files
- Rejects absolute paths and .. traversal
- Creates report in report.log

## Excel Format
| path | files |
|---|---|
| Unit-1 | notes.txt |
| Unit-1/Assignments | |

## How to Run
pip install openpyxl
python main.py

## Undo
Delete the root folder to undo the generated structure.