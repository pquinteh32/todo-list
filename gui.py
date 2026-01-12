import FreeSimpleGUI as sg
import main as tm

sg.theme('NeutralBlue')

########### Formatting to Table ###########

def table_content(json_list):
    table_list = []
    for item in json_list:
        table_list.append([item.get('title'), "Done" if item.get('completed') else "Pending", item.get('priority'), item.get('due_date'), tm.deadline(item.get('due_date')) if item.get('due_date') else "N/A"])
    return table_list
#######################################################


########### Form Pop-up Functions ###########

def newtask_form_popup():
    form_layout = [
        [sg.Text("Title", size=(15,1)), sg.Input(key='-TITLE-'), sg.Text("Priority", size=(10,1)), sg.Combo(['Low', 'Medium','High','Urgent'], key='-PRIORITY-')],
        [sg.Text("Description", size=(15,1)), sg.Multiline(key='-DESCRIP-',size=(40,3)), sg.Text("Due Date", size=(10,1)), sg.CalendarButton("Pick Date", close_when_date_chosen=True, target="-DATE_INPUT-", format='%A, %b %d, %Y'), sg.Input(key='-DATE_INPUT-', size=(10,1))],
        [sg.Button("Submit"), sg.Button("Cancel")]
        
    ]
    
    form_window = sg.Window("New Task", layout=form_layout, modal=True, keep_on_top=True, element_justification='left')
    event, values = form_window.read()
    form_window.close()

    if event == "Submit":
        return values
    else:
        return None
    
def editTask_form_popup(task):
    form_layout = [
        [sg.Text("Title", size=(15,1)), sg.Input(key='-NEW_TITLE-', default_text=task['title']), sg.Text("Priority", size=(10,1)), sg.Combo(['Low', 'Medium','High','Urgent'], key='-NEW_PRIORITY-', default_value=task['priority'])],
        [sg.Text("Description", size=(15,1)), sg.Multiline(key='-NEW_DESCRIP-',default_text=task['description'], size=(40,3)), sg.Text("Due Date", size=(10,1)), sg.CalendarButton("Pick Date", close_when_date_chosen=True, target="-NEW_DATE_INPUT-", format='%A, %b %d, %Y'), sg.Input(key='-NEW_DATE_INPUT-', size=(10,1),default_text=task['due_date'])],
        [sg.Button("Submit"), sg.Button("Cancel")]
    ]

    form_window = sg.Window("Edit Task", layout=form_layout, modal=True, keep_on_top=True)
    event, values = form_window.read()
    form_window.close()


    if event == "Submit":
        return values
    else:
        return None
    
#######################################################

########### Layout for Details Frame ###########

details = [
    [sg.Text("Title: "), sg.Input(key='-DETAILS_TITLE-', use_readonly_for_disable=True, size=(30,1),pad=(0,10),background_color="#e4eede")],
    [sg.Text("Status: "), sg.Input(key='-DETAILS_STATUS-', use_readonly_for_disable=True, size=(8,1),pad=(0,10),background_color="#e4eede")],
    [sg.Text("Description: "), sg.Multiline(key='-DETAILS_DESC-', disabled=True, size=(40,5),pad=(0,20),background_color="#e4eede")],
    [sg.Text("Priority: "), sg.Input(key='-DETAILS_PRIORITY-', use_readonly_for_disable=True, size=(8,1),pad=(0,10),background_color="#e4eede")],
    [sg.Text("Due Date: "), sg.Input(key='-DETAILS_DUEDATE-', use_readonly_for_disable=True, size=(20,1),pad=(0,10),background_color="#e4eede")],
    [sg.Text("Time left: "), sg.Input(key='-DETAILS_DEADLINE-', use_readonly_for_disable=True, size=(25,1),pad=(0,10),background_color="#e4eede")],
    [sg.Button("Mark as Completed", key='-CHANGE_STATUS-', enable_events=True)]
]


#######################################################

all_tasks = tm.load_tasks_file()

layout = [
    [sg.Text("Task List Application", font=("Helvetica", 18), justification='center', expand_x=True)],
    [sg.HorizontalSeparator(color="#5e908f", pad=(0,10))],
    [sg.Button("Add Task",), sg.Button("Edit Task"), sg.Button("Delete Task"), sg.Button("Save Work")],
    [sg.Table(values=table_content(all_tasks), headings= tm.headings, key='-LIST-', auto_size_columns=False, col_widths=[20,8,8,10,20], alternating_row_color="#628382" ,justification='left', num_rows=30, row_height=30 ,enable_events=True, vertical_scroll_only=False, expand_y=True, select_mode=sg.TABLE_SELECT_MODE_BROWSE ), sg.Frame("Task Information", layout=details, element_justification='left', size=(800,600), expand_x= True, key='-DETAILS-')],
]

window = sg.Window("Task List", layout=layout, size=(1100,500), resizable=True, enable_close_attempted_event=True)

while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSE_ATTEMPTED_EVENT:
        if sg.popup_yes_no("Do you want to save before exiting?", non_blocking=False, keep_on_top=True) == 'Yes':
            tm.save_tasks_file(all_tasks)
            break
        else:
            break

    elif event == "Add Task":
        task_data = newtask_form_popup()
        if task_data:
            new_task = tm.add_task(task_data['-TITLE-'], task_data['-DESCRIP-'], task_data['-DATE_INPUT-'], task_data['-PRIORITY-'])
            all_tasks.append(new_task)
            data_table = table_content(all_tasks)
            window['-LIST-'].update(data_table)
            sg.popup("Task added successfully!")
    elif event == '-LIST-':
        selected_index = values['-LIST-']
        if selected_index:
            selected_index = selected_index[0]
            selected_task = all_tasks[selected_index]
            window['-DETAILS_TITLE-'].update(selected_task['title'])
            window['-DETAILS_STATUS-'].update("Done" if selected_task['completed']  else "Pending")
            window['-DETAILS_DESC-'].update(selected_task['description'])
            window['-DETAILS_PRIORITY-'].update(selected_task['priority'])
            window['-DETAILS_DUEDATE-'].update(selected_task['due_date'])
            window['-DETAILS_DEADLINE-'].update(tm.deadline(selected_task['due_date']) if selected_task['due_date'] else "N/A")
        else:
            continue
    elif event == '-CHANGE_STATUS-':
        if values['-LIST-']:
            selected_index = values['-LIST-']
            if selected_index:
                selected_index = selected_index[0]
                all_tasks[selected_index]['completed'] = True
                data_table = table_content(all_tasks)
                window['-DETAILS_STATUS-'].update("Done")
                window['-LIST-'].update(data_table)
                sg.popup("Task marked as completed!")
        else:
            sg.popup("Please select a task to change its status.")
    elif event == "Edit Task":
        selected_index = values['-LIST-']
        if selected_index:
            selected_index = selected_index[0]
            selected_task = all_tasks[selected_index]
            task_data = editTask_form_popup(selected_task)
            if task_data:
                
                all_tasks[selected_index]['title'] = task_data['-NEW_TITLE-']
                all_tasks[selected_index]['description'] = task_data['-NEW_DESCRIP-']
                all_tasks[selected_index]['priority'] = task_data['-NEW_PRIORITY-']
                all_tasks[selected_index]['due_date'] = task_data['-NEW_DATE_INPUT-']

                data_table = table_content(all_tasks)
                window['-LIST-'].update(data_table)
                window['-DETAILS_TITLE-'].update(selected_task['title'])
                window['-DETAILS_STATUS-'].update("Done" if selected_task['completed']  else "Pending")
                window['-DETAILS_DESC-'].update(selected_task['description'])
                window['-DETAILS_PRIORITY-'].update(selected_task['priority'])
                window['-DETAILS_DUEDATE-'].update(selected_task['due_date'])
                window['-DETAILS_DEADLINE-'].update(tm.deadline(selected_task['due_date']) if selected_task['due_date'] else "N/A")
                sg.popup("Task edited successfully!")
        else:
            sg.popup("Please select a task to edit.")
    elif event == "Delete Task":
        selected_index = values['-LIST-']
        if selected_index:
            selected_index = selected_index[0]
            selected_task = all_tasks[selected_index]
            if sg.popup_yes_no(f"Are you sure you want to delete this task?\n--+{selected_task['title']}+--") == 'Yes':
                all_tasks.pop(selected_index)
                data_table = table_content(all_tasks)
                window['-LIST-'].update(data_table)
                sg.popup("Task deleted succesfully!")
            else:
                continue
        else:
            sg.popup("Please select a task to eliminate.")
    elif event == 'Save Work':
        tm.save_tasks_file(all_tasks)
        sg.popup("All tasks saved successfully!")


window.close()