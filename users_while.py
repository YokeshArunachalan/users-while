users = ["yo","si","ma","aa","ka"]
attempts = 3
print("Available Users" ,users)
while attempts > 0:
          user = str(input(f"\n Enter your ({attempts} attempts left): "))
          if user in users:
              print(f"Hello {user}!, I'm your assistant. How can i help you ! ")
              break
          else:
              print("\nINVALID USER NAME!")
              attempts -= 1
              if attempts == 0:
                 print("\nYOU HAVE ENTERED WRONG USER ID 3-TIMES!, YOU HAVE NO MORE ATTEMPTS LEFT!")
