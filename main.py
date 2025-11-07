import flet as ft
from datetime import datetime

def main_page(page: ft.Page):
    page.title = "Мое первое приложение"
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_text = ft.Text(value="Hello world")
    history_text = ft.Text("История приветствий:")
    favorites_text = ft.Text("Любимые имена:")

    greeting_history = []      
    favorite_names = []        
    last_name = {"value": None}  

    #Кнопка "отправить"
    def on_button_click(_):
        name = name_input.value.strip()

        if name:
            greeting_text.color = None
            greeting_text.value = f"Hello {name}"
            name_input.value = None
            last_name["value"] = name

            now = datetime.now()
            timestamp = now.strftime("%d/%m/%Y %H:%M:%S")

            #сохраняем полную информацию (время и имя)
            greeting_history.append({"time": now, "name": name})
            update_history_text(greeting_history)
        else:
            greeting_text.value = "Вы не ввели имя!"
            greeting_text.color = ft.Colors.RED

        page.update()

    #обновление текста истории
    def update_history_text(items):
        if items:
            lines = [
                f"{item['time'].strftime('%d/%m/%Y %H:%M:%S')}  {item['name']}"
                for item in items
            ]
            history_text.value = "История приветствий:\n" + "\n".join(lines)
        else:
            history_text.value = "История приветствий пуст"
        page.update()

    #Добавить в избранное
    def add_to_favorites(_):
        name = last_name["value"]
        if name and name not in favorite_names:
            favorite_names.append(name)
            favorites_text.value = "Любимые имена:\n" + "\n".join(favorite_names)
            page.update()

    #очистить историю
    def clear_history(_):
        greeting_history.clear()
        update_history_text(greeting_history)

    #переключение темы 
    def theme_mode(_):
        page.theme_mode = (
            ft.ThemeMode.DARK if page.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
        )
        page.update()

    #филтры по времени 
    def show_morning(_):
        morning = [item for item in greeting_history if item["time"].hour < 12]
        update_history_text(morning)

    def show_evening(_):
        evening = [item for item in greeting_history if item["time"].hour >= 12]
        update_history_text(evening)

    #лементы интерфейса
    name_input = ft.TextField(label="Введите имя", on_submit=on_button_click)
    send_button = ft.TextButton(text="Send", icon=ft.Icons.SEND_ROUNDED, on_click=on_button_click)
    add_fav_button = ft.ElevatedButton(text="Добавить в избранное ", on_click=add_to_favorites)
    clear_button = ft.ElevatedButton(text="Очистить", icon=ft.Icons.DELETE, on_click=clear_history)
    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6, on_click=theme_mode)

    morning_button = ft.TextButton("Показать только утренние приветствия ", on_click=show_morning)
    evening_button = ft.TextButton("Показать только вечерние привествия  ", on_click=show_evening)

   
    page.add(greeting_text,name_input,send_button,ft.Row([add_fav_button, clear_button, theme_button]),ft.Row([morning_button, evening_button]),history_text,favorites_text,)
        

ft.app(target=main_page)
