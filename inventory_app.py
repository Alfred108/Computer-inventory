import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from datetime import datetime
from typing import Dict, List, Any

class ITInventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("IT Department Inventory Management System - Alfred Arriola")
        self.root.geometry("1200x800")
        self.root.configure(bg='#2c3e50')
        
        # Initialize data storage
        self.inventory_data = {
            'IT Equipment': {
                'Monitors': [],
                'Mouse': [],
                'Keyboards': [],
                'Desktop': [],
                'Laptops': [],
                'Power Supplies': []
            },
            'POS Equipment': [],
            'DVR Equipment': []
        }
        
        # Load existing data
        self.load_data()
        
        # Create the GUI
        self.create_widgets()
        
        # Apply colorful styling
        self.apply_styling()
    
    def create_widgets(self):
        # Main title
        title_frame = tk.Frame(self.root, bg='#2c3e50')
        title_frame.pack(fill='x', padx=10, pady=10)
        
        title_label = tk.Label(
            title_frame, 
            text="🖥️ IT Department Inventory Management System",
            font=('Arial', 20, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Created by Alfred Arriola",
            font=('Arial', 12, 'italic'),
            fg='#bdc3c7',
            bg='#2c3e50'
        )
        subtitle_label.pack()
        
        # Main content frame
        main_frame = tk.Frame(self.root, bg='#34495e')
        main_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Left panel for categories and controls
        left_panel = tk.Frame(main_frame, bg='#34495e', width=300)
        left_panel.pack(side='left', fill='y', padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # Category selection
        category_frame = tk.LabelFrame(
            left_panel, 
            text="📁 Categories", 
            font=('Arial', 12, 'bold'),
            fg='#ecf0f1',
            bg='#34495e',
            relief='raised',
            bd=2
        )
        category_frame.pack(fill='x', pady=(0, 10))
        
        self.category_var = tk.StringVar(value="IT Equipment")
        self.category_combo = ttk.Combobox(
            category_frame,
            textvariable=self.category_var,
            values=list(self.inventory_data.keys()),
            state='readonly',
            font=('Arial', 10)
        )
        self.category_combo.pack(fill='x', padx=5, pady=5)
        self.category_combo.bind('<<ComboboxSelected>>', self.on_category_change)
        
        # Subcategory selection (for IT Equipment)
        self.subcategory_frame = tk.LabelFrame(
            left_panel,
            text="🔧 IT Equipment Types",
            font=('Arial', 12, 'bold'),
            fg='#ecf0f1',
            bg='#34495e',
            relief='raised',
            bd=2
        )
        self.subcategory_frame.pack(fill='x', pady=(0, 10))
        
        self.subcategory_var = tk.StringVar(value="Monitors")
        self.subcategory_combo = ttk.Combobox(
            self.subcategory_frame,
            textvariable=self.subcategory_var,
            values=list(self.inventory_data['IT Equipment'].keys()),
            state='readonly',
            font=('Arial', 10)
        )
        self.subcategory_combo.pack(fill='x', padx=5, pady=5)
        self.subcategory_combo.bind('<<ComboboxSelected>>', self.on_subcategory_change)
        
        # Control buttons
        control_frame = tk.LabelFrame(
            left_panel,
            text="⚙️ Controls",
            font=('Arial', 12, 'bold'),
            fg='#ecf0f1',
            bg='#34495e',
            relief='raised',
            bd=2
        )
        control_frame.pack(fill='x', pady=(0, 10))
        
        # Add item button
        add_btn = tk.Button(
            control_frame,
            text="➕ Add Item",
            command=self.add_item,
            font=('Arial', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='raised',
            bd=3,
            padx=10,
            pady=5
        )
        add_btn.pack(fill='x', padx=5, pady=2)
        
        # Delete item button
        delete_btn = tk.Button(
            control_frame,
            text="🗑️ Delete Item",
            command=self.delete_item,
            font=('Arial', 10, 'bold'),
            bg='#e74c3c',
            fg='white',
            relief='raised',
            bd=3,
            padx=10,
            pady=5
        )
        delete_btn.pack(fill='x', padx=5, pady=2)
        
        # Search functionality
        search_frame = tk.LabelFrame(
            left_panel,
            text="🔍 Search",
            font=('Arial', 12, 'bold'),
            fg='#ecf0f1',
            bg='#34495e',
            relief='raised',
            bd=2
        )
        search_frame.pack(fill='x', pady=(0, 10))
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=('Arial', 10),
            relief='sunken',
            bd=2
        )
        search_entry.pack(fill='x', padx=5, pady=2)
        search_entry.bind('<KeyRelease>', self.search_items)
        
        search_btn = tk.Button(
            search_frame,
            text="🔍 Search",
            command=self.search_items,
            font=('Arial', 9, 'bold'),
            bg='#3498db',
            fg='white',
            relief='raised',
            bd=2,
            padx=5,
            pady=2
        )
        search_btn.pack(fill='x', padx=5, pady=2)
        
        # Statistics frame
        stats_frame = tk.LabelFrame(
            left_panel,
            text="📊 Statistics",
            font=('Arial', 12, 'bold'),
            fg='#ecf0f1',
            bg='#34495e',
            relief='raised',
            bd=2
        )
        stats_frame.pack(fill='x', pady=(0, 10))
        
        self.stats_label = tk.Label(
            stats_frame,
            text="",
            font=('Arial', 9),
            fg='#ecf0f1',
            bg='#34495e',
            justify='left'
        )
        self.stats_label.pack(fill='x', padx=5, pady=5)
        
        # Right panel for inventory display
        right_panel = tk.Frame(main_frame, bg='#34495e')
        right_panel.pack(side='right', fill='both', expand=True)
        
        # Inventory display
        inventory_frame = tk.LabelFrame(
            right_panel,
            text="📦 Current Inventory",
            font=('Arial', 12, 'bold'),
            fg='#ecf0f1',
            bg='#34495e',
            relief='raised',
            bd=2
        )
        inventory_frame.pack(fill='both', expand=True)
        
        # Treeview for inventory display
        columns = ('ID', 'Name', 'Brand', 'Model', 'Serial', 'Status', 'Location', 'Date Added')
        self.tree = ttk.Treeview(inventory_frame, columns=columns, show='headings', height=20)
        
        # Configure columns
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor='center')
        
        # Scrollbar for treeview
        scrollbar = ttk.Scrollbar(inventory_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y', pady=5)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready - IT Department Inventory System")
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            relief='sunken',
            anchor='w',
            font=('Arial', 9),
            bg='#34495e',
            fg='#ecf0f1'
        )
        status_bar.pack(side='bottom', fill='x')
        
        # Load initial data
        self.refresh_display()
        self.update_statistics()
    
    def apply_styling(self):
        # Configure ttk styles
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure treeview style
        style.configure('Treeview', 
                       background='#ecf0f1',
                       foreground='#2c3e50',
                       fieldbackground='#ecf0f1',
                       font=('Arial', 9))
        
        style.configure('Treeview.Heading',
                       background='#3498db',
                       foreground='white',
                       font=('Arial', 9, 'bold'))
        
        # Configure combobox style
        style.configure('TCombobox',
                       fieldbackground='#ecf0f1',
                       background='#ecf0f1',
                       font=('Arial', 10))
    
    def on_category_change(self, event=None):
        category = self.category_var.get()
        if category == "IT Equipment":
            self.subcategory_frame.pack(fill='x', pady=(0, 10))
        else:
            self.subcategory_frame.pack_forget()
        self.refresh_display()
        self.update_statistics()
    
    def on_subcategory_change(self, event=None):
        self.refresh_display()
        self.update_statistics()
    
    def get_current_items(self):
        category = self.category_var.get()
        if category == "IT Equipment":
            subcategory = self.subcategory_var.get()
            return self.inventory_data[category][subcategory]
        else:
            return self.inventory_data[category]
    
    def refresh_display(self):
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get current items
        items = self.get_current_items()
        
        # Add items to treeview
        for item in items:
            self.tree.insert('', 'end', values=(
                item.get('id', ''),
                item.get('name', ''),
                item.get('brand', ''),
                item.get('model', ''),
                item.get('serial', ''),
                item.get('status', ''),
                item.get('location', ''),
                item.get('date_added', '')
            ))
    
    def add_item(self):
        # Create add item dialog
        dialog = AddItemDialog(self.root, self)
        self.root.wait_window(dialog.dialog)
    
    def delete_item(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("No Selection", "Please select an item to delete.")
            return
        
        # Get item details
        item_values = self.tree.item(selected_item[0])['values']
        item_name = item_values[1]
        
        # Confirm deletion
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete '{item_name}'?"):
            # Find and remove item from data
            items = self.get_current_items()
            for i, item in enumerate(items):
                if item.get('id') == item_values[0]:
                    items.pop(i)
                    break
            
            # Save data and refresh display
            self.save_data()
            self.refresh_display()
            self.update_statistics()
            self.status_var.set(f"Deleted item: {item_name}")
    
    def search_items(self, event=None):
        search_term = self.search_var.get().lower()
        if not search_term:
            self.refresh_display()
            return
        
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get current items and filter
        items = self.get_current_items()
        filtered_items = []
        
        for item in items:
            if (search_term in item.get('name', '').lower() or
                search_term in item.get('brand', '').lower() or
                search_term in item.get('model', '').lower() or
                search_term in item.get('serial', '').lower() or
                search_term in item.get('location', '').lower()):
                filtered_items.append(item)
        
        # Add filtered items to treeview
        for item in filtered_items:
            self.tree.insert('', 'end', values=(
                item.get('id', ''),
                item.get('name', ''),
                item.get('brand', ''),
                item.get('model', ''),
                item.get('serial', ''),
                item.get('status', ''),
                item.get('location', ''),
                item.get('date_added', '')
            ))
    
    def update_statistics(self):
        total_items = 0
        stats_text = ""
        
        for category, items in self.inventory_data.items():
            if category == "IT Equipment":
                category_total = sum(len(subitems) for subitems in items.values())
                stats_text += f"{category}: {category_total}\n"
                for subcat, subitems in items.items():
                    stats_text += f"  {subcat}: {len(subitems)}\n"
            else:
                category_total = len(items)
                stats_text += f"{category}: {category_total}\n"
            total_items += category_total
        
        stats_text = f"Total Items: {total_items}\n\n" + stats_text
        self.stats_label.config(text=stats_text)
    
    def save_data(self):
        try:
            with open('inventory_data.json', 'w') as f:
                json.dump(self.inventory_data, f, indent=2)
        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save data: {str(e)}")
    
    def load_data(self):
        try:
            if os.path.exists('inventory_data.json'):
                with open('inventory_data.json', 'r') as f:
                    self.inventory_data = json.load(f)
        except Exception as e:
            messagebox.showerror("Load Error", f"Failed to load data: {str(e)}")
    
    def add_item_to_inventory(self, item_data):
        category = self.category_var.get()
        if category == "IT Equipment":
            subcategory = self.subcategory_var.get()
            self.inventory_data[category][subcategory].append(item_data)
        else:
            self.inventory_data[category].append(item_data)
        
        self.save_data()
        self.refresh_display()
        self.update_statistics()
        self.status_var.set(f"Added item: {item_data['name']}")


class AddItemDialog:
    def __init__(self, parent, app):
        self.app = app
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Add New Item")
        self.dialog.geometry("500x600")
        self.dialog.configure(bg='#2c3e50')
        self.dialog.resizable(False, False)
        
        # Center the dialog
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Create form
        self.create_form()
        
        # Center on parent
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
    
    def create_form(self):
        # Title
        title_label = tk.Label(
            self.dialog,
            text="➕ Add New Inventory Item",
            font=('Arial', 16, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack(pady=10)
        
        # Form frame
        form_frame = tk.Frame(self.dialog, bg='#34495e', relief='raised', bd=2)
        form_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Form fields
        fields = [
            ("Item Name *", "name"),
            ("Brand *", "brand"),
            ("Model *", "model"),
            ("Serial Number", "serial"),
            ("Status", "status"),
            ("Location", "location"),
            ("Notes", "notes")
        ]
        
        self.entries = {}
        
        for i, (label_text, field_name) in enumerate(fields):
            # Label
            label = tk.Label(
                form_frame,
                text=label_text,
                font=('Arial', 10, 'bold'),
                fg='#ecf0f1',
                bg='#34495e',
                anchor='w'
            )
            label.grid(row=i, column=0, sticky='w', padx=10, pady=5)
            
            # Entry
            if field_name == "status":
                entry = ttk.Combobox(
                    form_frame,
                    values=["Available", "In Use", "Maintenance", "Retired"],
                    state='readonly',
                    font=('Arial', 10)
                )
                entry.set("Available")
            elif field_name == "notes":
                entry = tk.Text(
                    form_frame,
                    height=3,
                    width=30,
                    font=('Arial', 10),
                    relief='sunken',
                    bd=2
                )
            else:
                entry = tk.Entry(
                    form_frame,
                    font=('Arial', 10),
                    relief='sunken',
                    bd=2,
                    width=35
                )
            
            entry.grid(row=i, column=1, padx=10, pady=5, sticky='ew')
            self.entries[field_name] = entry
        
        # Configure grid weights
        form_frame.columnconfigure(1, weight=1)
        
        # Buttons
        button_frame = tk.Frame(self.dialog, bg='#2c3e50')
        button_frame.pack(fill='x', padx=20, pady=10)
        
        save_btn = tk.Button(
            button_frame,
            text="💾 Save Item",
            command=self.save_item,
            font=('Arial', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='raised',
            bd=3,
            padx=20,
            pady=5
        )
        save_btn.pack(side='left', padx=5)
        
        cancel_btn = tk.Button(
            button_frame,
            text="❌ Cancel",
            command=self.dialog.destroy,
            font=('Arial', 10, 'bold'),
            bg='#e74c3c',
            fg='white',
            relief='raised',
            bd=3,
            padx=20,
            pady=5
        )
        cancel_btn.pack(side='right', padx=5)
    
    def save_item(self):
        # Validate required fields
        required_fields = ['name', 'brand', 'model']
        for field in required_fields:
            if not self.entries[field].get().strip():
                messagebox.showerror("Validation Error", f"Please fill in the {field} field.")
                return
        
        # Get item data
        item_data = {
            'id': f"IT{len(self.app.get_current_items()) + 1:04d}",
            'name': self.entries['name'].get().strip(),
            'brand': self.entries['brand'].get().strip(),
            'model': self.entries['model'].get().strip(),
            'serial': self.entries['serial'].get().strip(),
            'status': self.entries['status'].get(),
            'location': self.entries['location'].get().strip(),
            'notes': self.entries['notes'].get('1.0', 'end').strip(),
            'date_added': datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        # Add to inventory
        self.app.add_item_to_inventory(item_data)
        
        # Close dialog
        self.dialog.destroy()
        messagebox.showinfo("Success", "Item added successfully!")


def main():
    root = tk.Tk()
    app = ITInventoryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
