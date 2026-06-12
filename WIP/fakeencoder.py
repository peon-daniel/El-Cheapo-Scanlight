class FakeEncoder:

    def read(self):
        cmd = input()

        if cmd == "a":
            return -1, False

        if cmd == "d":
            return 1, False

        if cmd == "s":
            return 0, True
        
        return 0, False
    
#     def read_button(self):
#         cmd = input("> ")
#         if cmd == "s":
#             return True
#         return False
        