from pyscript import  document 

m4 = {"m1": 300,"m2": 190,"m3": 160,}
menu1 = {"m1": "Onion Soup", "m2": "Croissants","m3": "Cremebrulee"}

def profile(e):
        l1 = document.getElementById("name").value 
        l2 = document.getElementById("address").value
        l3 = document.getElementById("phone").value

        selected_items = []
        total= 0 
        for item_id in m4:
            checkbox = document.getElementById(item_id)
            if checkbox.checked: 
                selected_items.append(menu1[item_id])
                total += m4[item_id]

        items_str = ", ".join(selected_items) if selected_items else "None"

        #l4 = display(l1, "".join(l2), "".join(l3), target="order")
        message = f"""
        Good Day! Here is your order information: <br> 
        {l1}, <br> {l2}, <br> {l3}, <br> {items_str}, <br> {total}
        """
        document.getElementById("order").innerHTML = message
    
    




        
    
        


