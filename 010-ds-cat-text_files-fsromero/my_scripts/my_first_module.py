import argparse

parser = argparse.ArgumentParser()
parser.add_argument(
    "--filepath", # argument name
    "-fp",  
    help="Path to the file to be processed",  # help message
    type=str,  # type of the argument
)
args = parser.parse_args()

if not args.filepath:
    print("No s'ha proporcionat cap ruta de fitxer")

print(f"Filepath provided: {args.filepath}, input type: {type(args.filepath)}")
