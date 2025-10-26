# IDEA LOGGER 🚀

A Python script to capture and organize your project ideas, saving them to a CSV file that can be easily imported into Google Sheets.

## Features

- **Simple Input Collection**: Capture idea name, category, description, and potential features
- **Predefined Categories**: Choose from Web App, Mobile App, Web/Mobile App, or Physical Product
- **CSV Export**: Automatically saves ideas to a CSV file for Google Sheets integration
- **Interactive Interface**: User-friendly command-line interface with clear prompts
- **Data Validation**: Ensures all required fields are filled before saving
- **Timestamp Tracking**: Automatically records when each idea was added
- **View Saved Ideas**: Browse through all your previously saved ideas

## Requirements

- Python 3.6 or higher
- No external packages required (uses only Python standard library)

## Installation

1. Clone or download this repository
2. Navigate to the `idea-logger` directory
3. Run the script directly with Python

## Usage

### Running the Script

```bash
python idea_logger.py
```

### Main Menu Options

1. **Add new idea** - Enter a new project idea
2. **View saved ideas** - Browse all saved ideas
3. **Quit** - Exit the program

### Adding an Idea

When you select "Add new idea", the script will prompt you for:

1. **Idea name** - A descriptive name for your project
2. **Category** - Choose from the predefined categories:
   - Web App
   - Mobile App
   - Web/Mobile App
   - Physical Product
3. **One-line description** - Brief description of your idea
4. **Potential features** - List of features (press Enter twice when done)

### CSV Output

The script creates a file called `idea_log.csv` with the following columns:

- `idea_name` - The name of your idea
- `category` - Selected category
- `description` - One-line description
- `potential_features` - Features separated by semicolons
- `date_added` - Timestamp when the idea was added

## Google Sheets Integration

1. Run the IDEA LOGGER script and add your ideas
2. Open Google Sheets
3. Go to File → Import → Upload
4. Select the `idea_log.csv` file
5. Choose your import options and click "Import data"

## Example Output

```
idea_name,category,description,potential_features,date_added
Task Manager,Web App,A productivity app for managing daily tasks,User authentication; Task creation; Due date tracking; Priority levels; Progress visualization,2024-01-15 14:30:22
Smart Home Hub,Physical Product,Centralized control system for home automation,WiFi connectivity; Mobile app control; Voice commands; Sensor integration; Energy monitoring,2024-01-15 14:35:18
```

## File Structure

```
idea-logger/
├── idea_logger.py      # Main script
├── requirements.txt    # Project requirements
├── README.md          # This file
└── idea_log.csv       # Generated CSV file (after first run)
```

## Error Handling

The script includes comprehensive error handling for:
- Invalid user inputs
- File I/O operations
- CSV formatting
- Keyboard interrupts (Ctrl+C)

## Customization

You can easily modify the script to:
- Add new categories
- Change the CSV filename
- Modify the output format
- Add new fields

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the IDEA LOGGER!

## License

This project is open source and available under the MIT License. 