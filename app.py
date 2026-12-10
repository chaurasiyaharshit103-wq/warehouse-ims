# File: app.py
import streamlit as st

class StockItem:
    def __init__(self, item_id, name, qty, price):
        self.item_id = item_id
        self.name = name
        self._qty = max(0, qty)
        self.price = max(0.0, price)

    @property
    def total_val(self):
        return self._qty * self.price

st.title('Warehouse Inventory Manager (OOP)')

item_name = st.text_input('Item Description:', 'Industrial Sensor')
qty = st.number_input('Stock Quantity:', min_value=0, value=25)
unit_price = st.number_input('Unit Price (Rs.):', min_value=0.0, value=1250.0)

if st.button('Register Stock Item'):
    item = StockItem('SKU-101', item_name, qty, unit_price)
    st.success(f'Registered {item.name} | Qty: {qty} | Unit: Rs. {unit_price:.2f} | Inventory Value: Rs. {item.total_val:,.2f}')