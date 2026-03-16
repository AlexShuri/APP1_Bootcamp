import os
from urllib.parse import urlparse
from table import result_table
import asyncio
import aiohttp
import aiofiles

def input_pach():
    return str(input("Введите путь для сохранения: "))

def check_exits_and_access(path):
    flag = False
    if os.path.isdir(path) and os.access(path, os.W_OK): # os.W_OK - константа, использующая для проверки прав записи
        flag = True
    return flag

def check_input_pwd():
    flag_input_pach = False
    path = None
    while not flag_input_pach:
        path = os.path.abspath(input_pach()) # создаем абсолюный путь из относительного, если абсолют то ничего не случиться
        # . или "" текущая .. предыдущая (название папки) или ./(название папки). следующая
        if check_exits_and_access(path):
            flag_input_pach = True
        else:
            print("Папка несуществует или нет прав доступа")
    return path

async def loading_pictures(session, path, url):
    try:
        async with session.get(url, timeout = 15) as response:
            if response.status == 200:
                parce = urlparse(url)
                file_name = os.path.basename(parce.path)
                dow = await response.read()
                full_path = os.path.join(path, file_name)
                async with aiofiles.open(full_path, 'wb') as file:
                    await file.write(dow)
                return [url, 'Успех']
            else:
                return [url, "Ошибка"]
    except:
        return [url, "Ошибка"]

async def input_url(path):
    task_list = list()
    # Имитирует клиента
    async with aiohttp.ClientSession() as session:
        while True:
            url = input("Введите ссылку для скачивание изображения: ")
            if not url:
                break
            # Создаем таск с заданием
            result = asyncio.create_task(loading_pictures(session, path, url))
            await asyncio.sleep(0.1)
            task_list.append(result)
        # Механиз для выполнения нескольких асинхронных задач и ожиданием завершением всех из них
        result_list = await asyncio.gather(*task_list, return_exceptions=True) # return_exceptions защита от падения, если будет ошибка
    return result_list
    
async def logic():
    path = check_input_pwd()
    result_list = await input_url(path)
    result_table(result_list)
    
async def main():
    await logic()

if __name__ == '__main__':
    asyncio.run(main())