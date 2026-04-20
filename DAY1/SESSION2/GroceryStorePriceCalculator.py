item_name = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price_per_unit = float(input("Enter price per unit: "))
membership_status = int(input("Enter membership status (1=member, 0=non-member): "))

subtotal = quantity * price_per_unit

if membership_status == 1:
    discount = 0.10 * subtotal
else:
    discount = 0.0


after_discount = subtotal - discount

if after_discount > 500:
    gst = 0.05 * after_discount
else:
    gst = 0.12 * after_discount

final_total = after_discount + gst


print("\n----- BILL DETAILS -----")
print(f"Item Name      : {item_name}")
print(f"Subtotal       : Rs {subtotal:.2f}")
print(f"Discount       : Rs {discount:.2f}")
print(f"GST Amount     : Rs {gst:.2f}")
print(f"Final Total    : Rs {final_total:.2f}")