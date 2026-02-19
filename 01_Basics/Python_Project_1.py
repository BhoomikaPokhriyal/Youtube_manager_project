import json
def load_data():
    try:
        with open("youtube.txt",'r') as file:
            test = json.load(file)
            # print(test)
            print(type(test)) #this is json list
            return test
    except FileNotFoundError: # error handling
        return []
    # finally:
    #     pass
def save_data_helper(videos): # this is defined to dump in the json file
    with open("youtube.txt",'w') as file:
        json.dump(videos,file)


def list_of_all(videos): # all these functions are supporting functions
    print('\n')
    print("*"*50)
    for index,video in enumerate(videos , start = 1):  # read about enumerate
        print(f"{index}.{video['name']} , Duration : {video['time']} ")
    print('\n')
    print("*"*50)

def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    videos.append({'name': name, 'time': time}) # we want a list like [{},{}]
    save_data_helper(videos)
def update_video(videos):
    pass
#     list_of_all(videos)
#     index = int(input("enter video number to update: "))
#     if 1<=index<=len(videos):
#         name = input("Enter new name: ")
#         time = input("Enter new time: ")
#         videos[index-1]={'name': name,'time': time}
#         save_data_helper(videos) # i forgot to do this step very very imp
#         print("Successfully updated!!")
#     else:
#         print("Invalid number entry")
def delete_video(videos):
    list_of_all(videos)
    index = int(input("Enter video number to be deleted: "))
    if 1<=index<=len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Invalid number entry!!")
def main(): # this is the point from where the main or the programs starts right align(ctrl+])
    while True:
        print("Youtube videos Manager | Choose anyone of the following option: ")
        print("1. List all youtube videos")
        print("2. Add a youtube video")
        print("3. Update youtube video details")
        print("4. Delete youtube video")
        print("5. Exit the app")
        choice = input("Enter your choice: ")
        videos = load_data()
        # print(videos)
        match choice:
            case '1':
                list_of_all(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:  # if pressed a number other than them
                print("Invalid choice!")
if __name__ == "__main__": # matching so that the main() could get executed first
    main()