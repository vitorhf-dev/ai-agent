
from functions.get_file_content import get_file_content
from functions.write_file import write_file

if __name__ == "__main__":

    r4 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(r4)
    
    r5 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(r5)

    r6 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(r6)
