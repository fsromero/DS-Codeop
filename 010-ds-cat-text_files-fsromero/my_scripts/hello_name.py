import argparse

parser = argparse.ArgumentParser()
parser.add_argument(
    "--name", # argument name
    "-n",  
    help="Name of the person",  # help message
    type=str,  # type of the argument
)

parser.add_argument(
    "--color", # argument name
    "-c",  
    help="Name of the person",  # help message
    type=str,  # type of the argument
)

args = parser.parse_args()

if not args.name:
    print("No s'ha proporcionat cap nom")

else:
    if args.color:
       print(f"Hello {args.name}.\nYour favourite color is {args.color}")
    else:
        print(f"Hello {args.name}")
