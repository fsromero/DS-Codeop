import argparse

from test_module import test_function

parser = argparse.ArgumentParser()
parser.add_argument(
    "--name", # argument name
    "-n",  
    help="Name of the person",  # help message
    type=str,  # type of the argument
)

parser.add_argument(
    "--last_name", # argument name
    "-l",  
    help="Last Name of the person",  # help message
    type=str,  # type of the argument
)

args = parser.parse_args()

#No hace falta según Marcos
# if not args.name:
#    print("No s'ha proporcionat cap nom")

#else:
    
if args.last_name:
    print(f"Hello {args.name} {args.last_name}!")
else:
    print(f"Hello {args.name}!")
    print(f"We are in {__name__}!")
    test_function()

#para hacerlo en una línea:
#print(f"Hello {args.name} {args.last_name or ''}!")
#pero queda un espacio después

#Compartido por Maribel
#lname=" " + args.last_name if args.last_name else ""
#print(f"Hello {args.name}{lname}")