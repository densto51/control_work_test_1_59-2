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
--------- beginning of events
07-16 05:35:23.523 30982 30982 I wm_on_create_called: [58097635,com.wireguard.android.activity.MainActivity,performCreate,51]
07-16 05:35:23.570 30982 30982 I wm_on_start_called: [58097635,com.wireguard.android.activity.MainActivity,handleStartActivity,45]
07-16 05:35:23.573 30982 30982 I wm_on_resume_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY,1]
07-16 05:35:23.634 30982 30982 I wm_on_top_resumed_gained_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:35:28.012 30982 30982 I wm_on_top_resumed_lost_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:35:28.013 30982 30982 I wm_on_paused_called: [58097635,com.wireguard.android.activity.MainActivity,performPause,1]
07-16 05:35:29.705 30982 30982 I wm_on_stop_called: [58097635,com.wireguard.android.activity.MainActivity,STOP_ACTIVITY_ITEM,6]
07-16 05:35:29.738 30982 30982 I wm_on_destroy_called: [58097635,com.wireguard.android.activity.MainActivity,performDestroy,5]
07-16 05:35:29.801 30982 30982 I auditd  : type=1400 audit(0.0:3531): avc:  denied  { getopt } for  comm="FinalizerDaemon" path="/dev/socket/usap_pool_primary" scontext=u:r:untrusted_app:s0:c254,c256,c512,c768 tcontext=u:r:zygote:s0 tclass=unix_stream_socket permissive=0 app=com.wireguard.android
--------- beginning of system
07-16 05:35:47.973 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:35:47.973 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:35:47.977 30982 30982 I wm_on_create_called: [58097635,com.wireguard.android.activity.MainActivity,performCreate,18]
07-16 05:35:47.981 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:35:47.981 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:35:48.001 30982 30982 I wm_on_start_called: [58097635,com.wireguard.android.activity.MainActivity,handleStartActivity,22]
07-16 05:35:48.029 30982 30982 I wm_on_activity_result_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY]
07-16 05:35:48.030 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:35:48.030 30982 30982 I wm_on_resume_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY,0]
07-16 05:35:48.038 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.MainActivity
07-16 05:35:48.055 30982 30982 I wm_on_top_resumed_gained_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:35:49.448 30982  4714 D TranClassInfo: instance successfully. com.transsion.hubcore.view.TranSurfaceControlImpl@53177bd from com.transsion.hubcore.view.ITranSurfaceControl
07-16 05:35:49.489 30982 30982 D TranClassInfo: instance successfully. com.transsion.hubcore.spdopts.appturbo.implement.TranAppturboComponentImpl@1b9c1b2 from com.transsion.hubcore.appturbo.ITranAppturboComponent
07-16 05:35:49.490 30982 30982 D TranClassInfo: instance successfully. com.transsion.hubcore.spdopts.magellan.implement.TranMagellanComponentImpl@6c7e503 from com.transsion.hubcore.magellan.ITranMagellanComponent
07-16 05:35:50.127 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.MainActivity
07-16 05:35:50.196 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:35:50.196 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:35:51.175 30982 30982 I wm_on_top_resumed_lost_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:35:51.182 30982 30982 I wm_on_paused_called: [58097635,com.wireguard.android.activity.MainActivity,performPause,0]
07-16 05:35:52.277 30982 30982 I wm_on_stop_called: [58097635,com.wireguard.android.activity.MainActivity,STOP_ACTIVITY_ITEM,2]
07-16 05:35:52.301 30982 30982 I wm_on_destroy_called: [58097635,com.wireguard.android.activity.MainActivity,performDestroy,3]
07-16 05:36:14.961 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:14.961 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:14.968 30982 30982 I wm_on_create_called: [58097635,com.wireguard.android.activity.MainActivity,performCreate,14]
07-16 05:36:14.971 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:14.971 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:15.003 30982 30982 I wm_on_start_called: [58097635,com.wireguard.android.activity.MainActivity,handleStartActivity,34]
07-16 05:36:15.014 30982 30982 I wm_on_activity_result_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY]
07-16 05:36:15.014 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:36:15.014 30982 30982 I wm_on_resume_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY,0]
07-16 05:36:15.020 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.MainActivity
07-16 05:36:15.034 30982 30982 I wm_on_top_resumed_gained_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:36:16.763 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.MainActivity
07-16 05:36:16.812 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:16.812 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:18.182 30982 30982 I wm_on_top_resumed_lost_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:36:18.184 30982 30982 I wm_on_paused_called: [58097635,com.wireguard.android.activity.MainActivity,performPause,0]
07-16 05:36:18.944 30982 30982 I wm_on_stop_called: [58097635,com.wireguard.android.activity.MainActivity,STOP_ACTIVITY_ITEM,2]
07-16 05:36:18.967 30982 30982 I wm_on_destroy_called: [58097635,com.wireguard.android.activity.MainActivity,performDestroy,4]
07-16 05:36:29.146 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:29.146 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:29.149 30982 30982 I wm_on_create_called: [58097635,com.wireguard.android.activity.MainActivity,performCreate,13]
07-16 05:36:29.153 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:29.153 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:29.176 30982 30982 I wm_on_start_called: [58097635,com.wireguard.android.activity.MainActivity,handleStartActivity,25]
07-16 05:36:29.189 30982 30982 I wm_on_activity_result_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY]
07-16 05:36:29.190 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:36:29.190 30982 30982 I wm_on_resume_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY,0]
07-16 05:36:29.197 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.MainActivity
07-16 05:36:29.215 30982 30982 I wm_on_top_resumed_gained_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:36:31.778 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.MainActivity
07-16 05:36:31.841 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:31.841 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:32.924 30982 30982 I wm_on_top_resumed_lost_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:36:32.925 30982 30982 I wm_on_paused_called: [58097635,com.wireguard.android.activity.MainActivity,performPause,0]
07-16 05:36:33.894 30982 30982 I wm_on_stop_called: [58097635,com.wireguard.android.activity.MainActivity,STOP_ACTIVITY_ITEM,1]
07-16 05:36:33.924 30982 30982 I wm_on_destroy_called: [58097635,com.wireguard.android.activity.MainActivity,performDestroy,3]
07-16 05:36:39.049 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:39.049 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:39.054 30982 30982 I wm_on_create_called: [58097635,com.wireguard.android.activity.MainActivity,performCreate,15]
07-16 05:36:39.058 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:39.058 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:39.085 30982 30982 I wm_on_start_called: [58097635,com.wireguard.android.activity.MainActivity,handleStartActivity,30]
07-16 05:36:39.099 30982 30982 I wm_on_activity_result_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY]
07-16 05:36:39.099 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:36:39.099 30982 30982 I wm_on_resume_called: [58097635,com.wireguard.android.activity.MainActivity,RESUME_ACTIVITY,1]
07-16 05:36:39.106 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.MainActivity
07-16 05:36:39.119 30982 30982 I wm_on_top_resumed_gained_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:36:41.819 30982 30982 I menu_item_selected: [0,Настройки]
07-16 05:36:41.867 30982 30982 I wm_on_top_resumed_lost_called: [58097635,com.wireguard.android.activity.MainActivity,topStateChangedWhenResumed]
07-16 05:36:41.868 30982 30982 I wm_on_paused_called: [58097635,com.wireguard.android.activity.MainActivity,performPause,0]
07-16 05:36:41.903 30982 30982 I wm_on_create_called: [154301184,com.wireguard.android.activity.SettingsActivity,performCreate,4]
07-16 05:36:41.908 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:41.908 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:41.928 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:41.929 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:36:41.931 30982 30982 I wm_on_start_called: [154301184,com.wireguard.android.activity.SettingsActivity,handleStartActivity,24]
07-16 05:36:41.932 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:36:41.932 30982 30982 I wm_on_resume_called: [154301184,com.wireguard.android.activity.SettingsActivity,RESUME_ACTIVITY,0]
07-16 05:36:41.936 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.SettingsActivity
07-16 05:36:41.948 30982 30982 I wm_on_top_resumed_gained_called: [154301184,com.wireguard.android.activity.SettingsActivity,topStateChangedWhenResumed]
07-16 05:36:42.416 30982 30982 I wm_on_stop_called: [58097635,com.wireguard.android.activity.MainActivity,STOP_ACTIVITY_ITEM,1]
07-16 05:36:42.438 30982 30982 I wm_on_destroy_called: [58097635,com.wireguard.android.activity.MainActivity,performDestroy,2]
07-16 05:37:04.046 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:04.046 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:04.049 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:04.049 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:04.060 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.SettingsActivity
07-16 05:37:07.115 30982 30982 I wm_on_top_resumed_lost_called: [154301184,com.wireguard.android.activity.SettingsActivity,topStateChangedWhenResumed]
07-16 05:37:07.118 30982 30982 I wm_on_paused_called: [154301184,com.wireguard.android.activity.SettingsActivity,performPause,0]
07-16 05:37:07.163 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:07.163 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:07.173 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:07.173 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:07.177 30982 30982 I wm_on_create_called: [66003500,com.wireguard.android.activity.LogViewerActivity,performCreate,19]
07-16 05:37:07.178 30982 30982 I wm_on_start_called: [66003500,com.wireguard.android.activity.LogViewerActivity,handleStartActivity,0]
07-16 05:37:07.179 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:37:07.179 30982 30982 I wm_on_resume_called: [66003500,com.wireguard.android.activity.LogViewerActivity,RESUME_ACTIVITY,0]
07-16 05:37:07.183 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.LogViewerActivity
07-16 05:37:07.193 30982 30982 I wm_on_top_resumed_gained_called: [66003500,com.wireguard.android.activity.LogViewerActivity,topStateChangedWhenResumed]
07-16 05:37:07.608 30982 30982 I wm_on_stop_called: [154301184,com.wireguard.android.activity.SettingsActivity,STOP_ACTIVITY_ITEM,1]
07-16 05:37:07.654 30982 30982 I wm_on_destroy_called: [154301184,com.wireguard.android.activity.SettingsActivity,performDestroy,3]
07-16 05:37:09.295 30982 30982 D chaoyu  : motong adjust overscroller os_friction: 0.68
07-16 05:37:09.762 30982 30982 D chaoyu  : motong adjust overscroller os_friction: 0.82
07-16 05:37:09.769 30982  4714 D TranClassInfo: instance successfully. com.transsion.hubcore.widget.TranScrollPolicyImpl@ea1e4f6 from com.transsion.hubcore.widget.ITranScrollPolicy
07-16 05:37:09.770 30982  4714 D TranClassInfo: instance successfully. com.transsion.hubcore.spdopts.magellan.implement.TranScrollPolicyMagellanImpl@af5a0f7 from com.transsion.hubcore.magellan.ITranMagellanScrollPolicyComponent
07-16 05:37:10.922 30982 30982 D chaoyu  : motong adjust overscroller os_friction: 0.68
07-16 05:37:22.932 30982 30982 D chaoyu  : motong adjust overscroller os_friction: 0.82
07-16 05:37:23.754 30982 30982 I wm_on_top_resumed_lost_called: [66003500,com.wireguard.android.activity.LogViewerActivity,topStateChangedWhenResumed]
07-16 05:37:23.757 30982 30982 I wm_on_paused_called: [66003500,com.wireguard.android.activity.LogViewerActivity,performPause,1]
07-16 05:37:25.018 30982 30982 I wm_on_activity_result_called: [66003500,com.wireguard.android.activity.LogViewerActivity,ACTIVITY_RESULT]
07-16 05:37:25.018 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:37:25.019 30982 30982 I wm_on_resume_called: [66003500,com.wireguard.android.activity.LogViewerActivity,RESUME_ACTIVITY,1]
07-16 05:37:25.019 30982 30982 I wm_on_top_resumed_gained_called: [66003500,com.wireguard.android.activity.LogViewerActivity,topWhenResuming]
07-16 05:37:25.852 30982 30982 I view_enqueue_input_event: [Motion - Cancel,com.wireguard.android/com.wireguard.android.activity.LogViewerActivity]
07-16 05:37:26.001 30982 30982 I wm_on_top_resumed_lost_called: [66003500,com.wireguard.android.activity.LogViewerActivity,topStateChangedWhenResumed]
07-16 05:37:26.003 30982 30982 I wm_on_paused_called: [66003500,com.wireguard.android.activity.LogViewerActivity,performPause,0]
07-16 05:37:26.055 30982 30982 I wm_on_create_called: [154301184,com.wireguard.android.activity.SettingsActivity,performCreate,14]
07-16 05:37:26.061 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:26.061 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:26.071 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:26.071 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:37:26.073 30982 30982 I wm_on_start_called: [154301184,com.wireguard.android.activity.SettingsActivity,handleStartActivity,13]
07-16 05:37:26.074 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:37:26.074 30982 30982 I wm_on_resume_called: [154301184,com.wireguard.android.activity.SettingsActivity,RESUME_ACTIVITY,1]
07-16 05:37:26.079 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.SettingsActivity
07-16 05:37:26.092 30982 30982 I wm_on_top_resumed_gained_called: [154301184,com.wireguard.android.activity.SettingsActivity,topStateChangedWhenResumed]
07-16 05:37:26.647 30982 30982 I wm_on_stop_called: [66003500,com.wireguard.android.activity.LogViewerActivity,LIFECYCLER_STOP_ACTIVITY,0]
07-16 05:37:26.649 30982 30982 I wm_on_destroy_called: [66003500,com.wireguard.android.activity.LogViewerActivity,performDestroy,0]
--------- beginning of main
07-16 05:37:28.615 30982 30982 V AutofillManager: requestHideFillUi(null): anchor = null
07-16 05:37:32.239 30982 30982 V AutofillManager: requestHideFillUi(null): anchor = null
07-16 05:37:32.331 30982 30982 W WindowOnBackDispatcher: sendCancelIfRunning: isInProgress=falsecallback=androidx.navigationevent.OnBackInvokedInput$createOnBackAnimationCallback$1@d18f326
07-16 05:37:36.660 30982 30982 W WindowOnBackDispatcher: sendCancelIfRunning: isInProgress=falsecallback=androidx.navigationevent.OnBackInvokedInput$createOnBackAnimationCallback$1@d18f326
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: Не удалось экспортировать туннели: Туннелей не существует
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: java.lang.IllegalArgumentException: Туннелей не существует
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: 	at com.google.android.material.textfield.TextInputLayout$$ExternalSyntheticLambda1.m$1(r8-map-id-dcbeec03c37e5bc6db76e247b402b1f66368c16ecf5805b07de51cd56e3b0574:24)
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: 	at com.wireguard.android.model.TunnelManager$create$2.invokeSuspend(r8-map-id-dcbeec03c37e5bc6db76e247b402b1f66368c16ecf5805b07de51cd56e3b0574:324)
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: 	at kotlin.coroutines.jvm.internal.BaseContinuationImpl.resumeWith(r8-map-id-dcbeec03c37e5bc6db76e247b402b1f66368c16ecf5805b07de51cd56e3b0574:8)
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: 	at kotlinx.coroutines.DispatchedTask.run(r8-map-id-dcbeec03c37e5bc6db76e247b402b1f66368c16ecf5805b07de51cd56e3b0574:114)
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: 	at androidx.core.app.ActivityRecreator$1.run(r8-map-id-dcbeec03c37e5bc6db76e247b402b1f66368c16ecf5805b07de51cd56e3b0574:11)
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: 	at kotlinx.coroutines.scheduling.TaskImpl.run(r8-map-id-dcbeec03c37e5bc6db76e247b402b1f66368c16ecf5805b07de51cd56e3b0574:3)
07-16 05:37:36.662 30982 30982 E WireGuard/ZipExporterPreference: 	at kotlinx.coroutines.scheduling.CoroutineScheduler$Worker.run(r8-map-id-dcbeec03c37e5bc6db76e247b402b1f66368c16ecf5805b07de51cd56e3b0574:88)
07-16 05:37:39.242 30982 30982 V AutofillManager: requestHideFillUi(null): anchor = null
07-16 05:37:39.382 30982 30982 I wm_on_top_resumed_lost_called: [154301184,com.wireguard.android.activity.SettingsActivity,topStateChangedWhenResumed]
07-16 05:37:39.385 30982 30982 I wm_on_paused_called: [154301184,com.wireguard.android.activity.SettingsActivity,performPause,0]
07-16 05:37:39.945 30982  4664 D OpenGLRenderer: endAllActiveAnimators on 0xb400007b58545a30 (RippleDrawable) with handle 0xb4000079a84e0810
07-16 05:37:39.945 30982  4664 I GED     : ged_boost_gpu_freq, level 100, eOrigin 2, final_idx 31, oppidx_max 31, oppidx_min 0
07-16 05:37:39.997 30982  4645 D BLASTBufferQueue: [VRI[SettingsActivity]#12](f:0,a:1) destructor()
07-16 05:37:39.997 30982  4645 D BufferQueueConsumer: [VRI[SettingsActivity]#12(BLAST Consumer)12](id:79060000000c,api:0,p:-1,c:30982) disconnect
07-16 05:37:40.109 30982  4664 I GED     : ged_boost_gpu_freq, level 100, eOrigin 2, final_idx 31, oppidx_max 31, oppidx_min 0
07-16 05:37:40.115 30982 30982 I wm_on_stop_called: [154301184,com.wireguard.android.activity.SettingsActivity,STOP_ACTIVITY_ITEM,5]
07-16 05:37:40.162 30982  4664 I GED     : ged_boost_gpu_freq, level 100, eOrigin 2, final_idx 31, oppidx_max 31, oppidx_min 0
07-16 05:37:40.214 30982 30982 D ActivityThread: mToDestroying.remove:ActivityRecord{6a2b7d token=android.os.BinderProxy@684508a {com.wireguard.android/com.wireguard.android.activity.SettingsActivity}}
07-16 05:37:40.214 30982 30982 W WindowOnBackDispatcher: sendCancelIfRunning: isInProgress=falsecallback=android.app.Activity$$ExternalSyntheticLambda0@a4f8c6
07-16 05:37:40.217 30982 30982 I wm_on_destroy_called: [154301184,com.wireguard.android.activity.SettingsActivity,performDestroy,3]
07-16 05:37:40.333 30982  4664 I GED     : ged_boost_gpu_freq, level 100, eOrigin 2, final_idx 31, oppidx_max 31, oppidx_min 0
07-16 05:37:40.334 30982 30982 D View    : [Warning] assignParent to null: this = DecorView@e793bb4[SettingsActivity]
07-16 05:37:40.351 30982 30982 D InputTransport: Destroy ARC handle: 0xb4000079a84ac910
07-16 05:37:40.384 30982  4664 I GED     : ged_boost_gpu_freq, level 100, eOrigin 2, final_idx 31, oppidx_max 31, oppidx_min 0
07-16 05:37:40.384 30982  4664 I GED     : ged_boost_gpu_freq, level 100, eOrigin 2, final_idx 31, oppidx_max 31, oppidx_min 0
07-16 05:38:11.702 30982  7083 D libMEOW : meow new tls: 0xb400007b386c0260
07-16 05:38:11.703 30982  7083 D libMEOW : applied 1 plugins for [com.wireguard.android]:
07-16 05:38:11.703 30982  7083 D libMEOW :   plugin 1: [libMEOW_gift.so]: 0xb400007978478030
07-16 05:38:11.703 30982  7083 D libMEOW : rebuild call chain: 0xb400007b386d0270
07-16 05:38:11.703 30982  7083 D libMEOW : meow delete tls: 0xb400007b386c0260
07-16 05:38:11.729 30982 30982 D ActivityThread: ++ activityComponent:com.wireguard.android/com.wireguard.android.activity.SettingsActivity counts:1 ALEAK_CLEAR_SUPPORT:true
07-16 05:38:11.750 30982 30982 I wm_on_create_called: [154301184,com.wireguard.android.activity.SettingsActivity,performCreate,14]
07-16 05:38:11.756 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:38:11.756 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:38:11.761 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:38:11.761 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:38:11.762 30982 30982 I wm_on_start_called: [154301184,com.wireguard.android.activity.SettingsActivity,handleStartActivity,8]
07-16 05:38:11.763 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:38:11.763 30982 30982 I wm_on_resume_called: [154301184,com.wireguard.android.activity.SettingsActivity,RESUME_ACTIVITY,0]
07-16 05:38:11.769 30982 30982 D VRI[SettingsActivity]: hardware acceleration = true, forceHwAccelerated = false
07-16 05:38:11.770 30982 30982 I config_debug: updateDecorCaptionStatus: {0.85 250mcc11mnc [ru_RU] ldltr sw360dp w360dp h784dp 320dpi nrml long port finger -keyb/v/h -nav/h winConfig={ mBounds=Rect(0, 0 - 720, 1640) mAppBounds=Rect(0, 72 - 720, 1640) mMaxBounds=Rect(0, 0 - 720, 1640) mDisplayRotation=ROTATION_0 mWindowingMode=fullscreen mDisplayWindowingMode=fullscreen mMultiWindowMode=normal mMultiWindowId=0 mWindowResiable=6 mInLargeScreen=-1 mActivityType=standard mAlwaysOnTop=undefined mRotation=ROTATION_0 mUiOptSpec=-1 mCurDisplayId=-1} s.1 fontWeightAdjustment=0} fromMultiWindow: false
07-16 05:38:11.770 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.SettingsActivity
07-16 05:38:11.779 30982 30982 D InputTransport: Create ARC handle: 0xb4000079a8495a50
07-16 05:38:11.779 30982 30982 D InputEventReceiver: Input log is disabled in InputEventReceiver.
07-16 05:38:11.779 30982 30982 D InputTransport: Input log is disabled in InputChannel.
07-16 05:38:11.782 30982 30982 I wm_on_top_resumed_gained_called: [154301184,com.wireguard.android.activity.SettingsActivity,topStateChangedWhenResumed]
07-16 05:38:11.807 30982 30982 D BufferQueueConsumer: [](id:79060000000d,api:0,p:-1,c:30982) connect: controlledByApp=false
07-16 05:38:11.809 30982 30982 I config_debug: updateDecorCaptionStatus: {0.85 250mcc11mnc [ru_RU] ldltr sw360dp w360dp h784dp 320dpi nrml long port finger -keyb/v/h -nav/h winConfig={ mBounds=Rect(0, 0 - 720, 1640) mAppBounds=Rect(0, 72 - 720, 1640) mMaxBounds=Rect(0, 0 - 720, 1640) mDisplayRotation=ROTATION_0 mWindowingMode=fullscreen mDisplayWindowingMode=fullscreen mMultiWindowMode=normal mMultiWindowId=0 mWindowResiable=6 mInLargeScreen=-1 mActivityType=standard mAlwaysOnTop=undefined mRotation=ROTATION_0 mUiOptSpec=-1 mCurDisplayId=-1} s.1 fontWeightAdjustment=0} fromMultiWindow: true
07-16 05:38:11.810 30982  4664 E OpenGLRenderer: Unable to match the desired swap behavior.
07-16 05:38:11.836 30982 30982 D AutofillManager: Fill dialog is enabled:false, hints=[password, passwordAuto, creditCardNumber, creditCardSecurityCode, creditCardExpirationDate]
07-16 05:38:11.836 30982 30982 V TextView: notifyAutoFillManagerAfterTextChanged
07-16 05:38:11.836 30982 30982 V AutofillManager: notifyValueChanged(1073741826): ignoring on state UNKNOWN
07-16 05:38:11.842 30982 30982 V TextView: notifyAutoFillManagerAfterTextChanged
07-16 05:38:11.842 30982 30982 V AutofillManager: notifyValueChanged(1073741826): ignoring on state UNKNOWN
07-16 05:38:11.854 30982 30982 V AutofillManager: notifyValueChanged(1073741826): ignoring on state UNKNOWN
07-16 05:38:11.854 30982 30982 V AutofillManager: notifyValueChanged(1073741826): ignoring on state UNKNOWN
07-16 05:38:11.855 30982 30982 D AutofillManager: notifyViewEnteredForFillDialog:1073741826
07-16 05:38:11.883 30982  4664 D BLASTBufferQueue: [VRI[SettingsActivity]#13](f:0,a:1) acquireNextBufferLocked size=720x1640 mFrameNumber=1 applyTransaction=true mTimestamp=3283368106887(auto) mPendingTransactions.size=0 graphicBufferId=133066676764755 transform=0
07-16 05:38:14.341 30982 30982 V AutofillManager: requestHideFillUi(null): anchor = null
07-16 05:38:14.445 30982 30982 I wm_on_top_resumed_lost_called: [154301184,com.wireguard.android.activity.SettingsActivity,topStateChangedWhenResumed]
07-16 05:38:14.448 30982 30982 I wm_on_paused_called: [154301184,com.wireguard.android.activity.SettingsActivity,performPause,1]
07-16 05:38:14.477 30982  7096 D libMEOW : meow new tls: 0xb400007b386c0260
07-16 05:38:14.477 30982  7096 D libMEOW : applied 1 plugins for [com.wireguard.android]:
07-16 05:38:14.477 30982  7096 D libMEOW :   plugin 1: [libMEOW_gift.so]: 0xb400007978478030
07-16 05:38:14.477 30982  7096 D libMEOW : rebuild call chain: 0xb400007b386d0270
07-16 05:38:14.477 30982  7096 D libMEOW : meow delete tls: 0xb400007b386c0260
07-16 05:38:14.479 30982 30982 D ActivityThread: ++ activityComponent:com.wireguard.android/com.wireguard.android.activity.LogViewerActivity counts:1 ALEAK_CLEAR_SUPPORT:true
07-16 05:38:14.489 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:38:14.489 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:38:14.495 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:38:14.495 30982 30982 D chaoyu  : default scroll_friction: 0.015
07-16 05:38:14.500 30982 30982 I wm_on_create_called: [200464881,com.wireguard.android.activity.LogViewerActivity,performCreate,14]
07-16 05:38:14.500 30982 30982 I wm_on_start_called: [200464881,com.wireguard.android.activity.LogViewerActivity,handleStartActivity,0]
07-16 05:38:14.501 30982 30982 D TranActivityAppturboImpl: onResumeHork
07-16 05:38:14.502 30982 30982 I wm_on_resume_called: [200464881,com.wireguard.android.activity.LogViewerActivity,RESUME_ACTIVITY,0]
07-16 05:38:14.505 30982 30982 D VRI[LogViewerActivity]: hardware acceleration = true, forceHwAccelerated = false
07-16 05:38:14.505 30982 30982 I config_debug: updateDecorCaptionStatus: {0.85 250mcc11mnc [ru_RU] ldltr sw360dp w360dp h784dp 320dpi nrml long port finger -keyb/v/h -nav/h winConfig={ mBounds=Rect(0, 0 - 720, 1640) mAppBounds=Rect(0, 72 - 720, 1640) mMaxBounds=Rect(0, 0 - 720, 1640) mDisplayRotation=ROTATION_0 mWindowingMode=fullscreen mDisplayWindowingMode=fullscreen mMultiWindowMode=normal mMultiWindowId=0 mWindowResiable=6 mInLargeScreen=-1 mActivityType=standard mAlwaysOnTop=undefined mRotation=ROTATION_0 mUiOptSpec=-1 mCurDisplayId=-1} s.1 fontWeightAdjustment=0} fromMultiWindow: false
07-16 05:38:14.505 30982 30982 D ViewRootImpl: setView appearance:24 com.wireguard.android/com.wireguard.android.activity.LogViewerActivity
07-16 05:38:14.513 30982 30982 D InputTransport: Create ARC handle: 0xb4000079a84dbe00
07-16 05:38:14.513 30982 30982 D InputEventReceiver: Input log is disabled in InputEventReceiver.
07-16 05:38:14.513 30982 30982 D InputTransport: Input log is disabled in InputChannel.
07-16 05:38:14.516 30982 30982 I wm_on_top_resumed_gained_called: [200464881,com.wireguard.android.activity.LogViewerActivity,topStateChangedWhenResumed]
07-16 05:38:14.558 30982 30982 D BufferQueueConsumer: [](id:79060000000e,api:0,p:-1,c:30982) connect: controlledByApp=false
07-16 05:38:14.560 30982 30982 I config_debug: updateDecorCaptionStatus: {0.85 250mcc11mnc [ru_RU] ldltr sw360dp w360dp h784dp 320dpi nrml long port finger -keyb/v/h -nav/h winConfig={ mBounds=Rect(0, 0 - 720, 1640) mAppBounds=Rect(0, 72 - 720, 1640) mMaxBounds=Rect(0, 0 - 720, 1640) mDisplayRotation=ROTATION_0 mWindowingMode=fullscreen mDisplayWindowingMode=fullscreen mMultiWindowMode=normal mMultiWindowId=0 mWindowResiable=6 mInLargeScreen=-1 mActivityType=standard mAlwaysOnTop=undefined mRotation=ROTATION_0 mUiOptSpec=-1 mCurDisplayId=-1} s.1 fontWeightAdjustment=0} fromMultiWindow: true
07-16 05:38:14.561 30982  4664 E OpenGLRenderer: Unable to match the desired swap behavior.
07-16 05:38:14.570 30982  4664 D BLASTBufferQueue: [VRI[LogViewerActivity]#14](f:0,a:1) acquireNextBufferLocked size=720x1640 mFrameNumber=1 applyTransaction=true mTimestamp=3286055801887(auto) mPendingTransactions.size=0 graphicBufferId=133066676764756 transform=0
07-16 05:38:14.929 30982  4664 D OpenGLRenderer: endAllActiveAnimators on 0xb400007b5852b7c0 (RippleDrawable) with handle 0xb4000079a84c69b0
07-16 05:38:14.950 30982 30982 I wm_on_stop_called: [154301184,com.wireguard.android.activity.SettingsActivity,STOP_ACTIVITY_ITEM,0]
07-16 05:38:14.951 30982  5616 D BLASTBufferQueue: [VRI[SettingsActivity]#13](f:0,a:1) destructor()
07-16 05:38:14.951 30982  5616 D BufferQueueConsumer: [VRI[SettingsActivity]#13(BLAST Consumer)13](id:79060000000d,api:0,p:-1,c:30982) disconnect
07-16 05:38:14.982 30982 30982 D ActivityThread: mToDestroying.remove:ActivityRecord{4ab15bd token=android.os.BinderProxy@684508a {com.wireguard.android/com.wireguard.android.activity.SettingsActivity}}
07-16 05:38:14.982 30982 30982 W WindowOnBackDispatcher: sendCancelIfRunning: isInProgress=falsecallback=android.app.Activity$$ExternalSyntheticLambda0@f7882fb
07-16 05:38:14.984 30982 30982 I wm_on_destroy_called: [154301184,com.wireguard.android.activity.SettingsActivity,performDestroy,2]
07-16 05:38:14.986 30982 30982 D View    : [Warning] assignParent to null: this = DecorView@3eacd71[SettingsActivity]
07-16 05:38:14.994 30982 30982 D InputTransport: Destroy ARC handle: 0xb4000079a8495a50
07-16 05:38:15.729 30982 30982 D AutofillManager: Fill dialog is enabled:false, hints=[password, passwordAuto, creditCardNumber, creditCardSecurityCode, creditCardExpirationDate]
07-16 05:38:15.729 30982 30982 V AutofillManager: requestHideFillUi(null): anchor = null
07-16 05:38:15.845 30982 30982 I menu_item_selected: [0,Экспорт журнала в файл]