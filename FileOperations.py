


from py_compile import main


def read_file():
    relative_path ='file.txt'
    
    with open(relative_path, 'r') as file:
        content = file.read()
        print(content)

def write_file():
    relative_path = 'file.txt'

    txt_to_write = input('Enter text to write to the file: ')
    with open(relative_path, 'a') as file:
        file.write(txt_to_write)

read_file()
write_file()