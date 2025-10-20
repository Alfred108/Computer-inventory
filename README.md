# 🖥️ IT Department Inventory Management System

**Created by Alfred Arriola**

A comprehensive, colorful, and user-friendly inventory management application designed specifically for IT departments. This application helps track and manage various IT equipment, POS systems, and DVR equipment.

## ✨ Features

### 📦 Equipment Categories
- **IT Equipment**
  - Monitors
  - Mouse
  - Keyboards
  - Desktop Computers
  - Laptops
  - Power Supplies
- **POS Equipment**
- **DVR Equipment**

### 🛠️ Core Functionality
- ➕ **Add Items**: Add new inventory items with detailed information
- 🗑️ **Delete Items**: Remove items from inventory with confirmation
- 🔍 **Search & Filter**: Find items quickly by name, brand, model, serial, or location
- 📊 **Statistics**: Real-time inventory statistics and counts
- 💾 **Data Persistence**: Automatic save/load of inventory data
- 🎨 **Colorful Interface**: Modern, professional UI with color-coded sections

### 📋 Item Information
Each inventory item includes:
- Unique ID
- Item Name
- Brand
- Model
- Serial Number
- Status (Available, In Use, Maintenance, Retired)
- Location
- Date Added
- Notes

## 🚀 Installation & Usage

### Prerequisites
- Python 3.6 or higher
- Windows operating system (optimized for Windows)



### First Run
- The application will create an `inventory_data.json` file to store your inventory data
- Start by adding items using the "Add Item" button
- Use the category dropdown to switch between different equipment types

## 🎯 How to Use

### Adding Items
1. Select the appropriate category (IT Equipment, POS Equipment, or DVR Equipment)
2. For IT Equipment, select the specific type (Monitors, Mouse, etc.)
3. Click "Add Item" button
4. Fill in the required fields (Name, Brand, Model)
5. Add optional information (Serial, Status, Location, Notes)
6. Click "Save Item"

### Managing Items
- **View Items**: Items are displayed in a table format with all details
- **Search Items**: Use the search box to find specific items
- **Delete Items**: Select an item and click "Delete Item" (with confirmation)
- **Statistics**: View real-time counts of items in each category

### Data Management
- All data is automatically saved to `inventory_data.json`
- The file is created in the same directory as the application
- Data persists between application sessions

## 🎨 Interface Design

The application features a modern, professional interface with:
- **Dark Theme**: Easy on the eyes with professional color scheme
- **Color-Coded Sections**: Different colors for different functions
- **Intuitive Layout**: Left panel for controls, right panel for data display
- **Responsive Design**: Adapts to different window sizes
- **Status Bar**: Shows current operations and system status

## 📁 File Structure

```
IT-Inventory-System/
├── inventory_app.py      # Main application file
├── requirements.txt      # Python dependencies
├── README.md            # This documentation
└── inventory_data.json  # Data file (created automatically)
```

## 🔧 Technical Details

### Built With
- **Python 3.6+**
- **Tkinter**: GUI framework (built-in with Python)
- **JSON**: Data persistence
- **Datetime**: Date/time handling

### Key Classes
- `ITInventoryApp`: Main application class
- `AddItemDialog`: Dialog for adding new items

### Data Storage
- JSON format for easy reading and backup
- Automatic backup on every change
- Cross-platform compatible data format

## 🛡️ Data Safety

- All data is stored locally in `inventory_data.json`
- No external dependencies or internet connection required
- Regular automatic saves prevent data loss
- Easy to backup by copying the JSON file

## 🔄 Future Enhancements

Potential future features:
- Export to Excel/CSV
- Barcode scanning support
- Advanced reporting
- Multi-user support
- Cloud synchronization
- Equipment maintenance scheduling

## 📞 Support

For questions or issues with this application, please contact:
**Alfred Arriola**

## 📄 License

This application is created for internal IT department use.

---

**Version**: 1.0  
**Last Updated**: 2024  
**Compatibility**: Windows 10/11, Python 3.6+
