import flet as ft
from db import main_db

def main_page(page: ft.Page):
    page.title = "Список продуктов"
    page.theme_mode = ft.ThemeMode.DARK
    product_list = ft.Column(spacing=20, scroll=ft.ScrollMode.ADAPTIVE, expand=True)
    filter_type = "all"


    def load_products():
        product_list.controls.clear()
        for product_id, product_text, completed in main_db.get_products(filter_type):
            product_list.controls.append(view_products(product_id=product_id, 
                                                       product_text=product_text, completed=completed))
    page.update()

    def view_products(product_id, product_text, completed=None):
        product_field = ft.TextField(value=product_text, expand=True, read_only=True)
        checkbox = ft.Checkbox(value=bool(completed), on_change=lambda e: toggle_product(product_id, 
                                                                                        completed=e.control.value))

    #def save_edit(_):
        #main_db.update_product(product_id=product_id, new_product=product_field.value)
        #product_field.read_only = True

    #save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=save_edit)

        def delete_product(e):
            main_db.delete_product(product_id=product_id)
            product_list.controls.remove(e.control.parent)
            product_list.update()

        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_product)
    
    #def enable_edit(_)

        return ft.Row([checkbox, product_field, delete_button])

    def toggle_product(product_id, completed):
        print(completed)
        main_db.update_product(product_id=product_id, completed=int(completed))
        print(completed)
        page.update()

    def add_product_flet(_):
        if product_input.value:
            product_text = product_input.value.strip()
            product_id = main_db.add_product(product=product_text)
            product_input.value = None
            product_list.controls.append(view_products(product_id=product_id, product_text=product_text, completed=0))
            page.update()
    product_input = ft.TextField(label="Введите название продукта", on_submit=add_product_flet)

    def set_filter(filter_value):
        nonlocal filter_type
        print(filter_type)
        filter_type = filter_value
        print(filter_type)
        page.update()
        load_products()

    def clear_completed(_):
        if hasattr(main_db, "clear_completed_products"):
            main_db.clear_completed_products()
        elif hasattr(main_db, "delete_product_by_status"):
            main_db.delete_product_by_status(completed=1)
        else:
            main_db.delete_completed()
        load_products()
    
    filter_buttons = ft.Row([
        ft.ElevatedButton("Все", on_click=lambda _: set_filter("all")),
        ft.ElevatedButton("Некупленные", on_click=lambda _: set_filter("uncomplete")),
        ft.ElevatedButton("Купленные", on_click=lambda _: set_filter("complete")),
    ])


    page.add(product_input, filter_buttons, product_list)
    load_products()

if __name__ == "__main__":
    main_db.init_db()
    ft.run(main_page)