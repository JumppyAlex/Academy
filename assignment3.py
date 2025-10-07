
def calculate_discount(price, discount_percent):
  """
  Calculates the final price after applying a discount.

  Args:
    price (float): The original price of the item.
    discount_percent (float): The discount percentage.

  Returns:
    float: The final price after the discount, or the original price 
           if the discount percentage is less than 20%.
  """
  if discount_percent >= 20:
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price
  else:
    return price

final_price_1 = calculate_discount(100, 25)
print(f"Price with a 25% discount: {final_price_1}")

final_price_2 = calculate_discount(100, 15)
print(f"Price with a 15% discount: {final_price_2}")

def calculate_discount(original_price, discount_percentage):
    """
    Calculates the final price of an item after applying a discount.

    Args:
        original_price (float): The original price of the item.
        discount_percentage (float): The percentage discount to apply (e.g., 10 for 10%).

    Returns:
        float: The final price after applying the discount, or the original price if no discount.
    """
    if discount_percentage < 0:
        return original_price 
    

    discount_amount = original_price * (discount_percentage / 100)
    

    final_price = original_price - discount_amount
    
    return final_price

try:
    price = float(input("Enter the original price of the item: "))
    discount = float(input("Enter the discount percentage (e.g., 10 for 10%): "))

    final_item_price = calculate_discount(price, discount)

    if discount > 0:
        print(f"The final price after a {discount}% discount is: ${final_item_price:.2f}")
    else:
        print(f"No discount applied. The original price is: ${price:.2f}")

except ValueError:
    print("Invalid input. Please enter numbers for the price and discount.")




