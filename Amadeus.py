import torch
from train import BigramLanguageModel
from train import decode
from train import encode
from train import device
from train import checkpoint_file

checkpoint = torch.load(checkpoint_file, map_location=device)

max_new_tokens = 200

model = BigramLanguageModel().to(device)
model.load_state_dict(checkpoint["model_state_dict"])
model.eval()

conversation = ""

while True:

    user_input = input("<me> ")

    if user_input.lower() == "exit":
        break

    conversation += f"<me> {user_input}\n"

    context = torch.tensor([encode(conversation)],dtype=torch.long,device=device)

    output = model.generate(context,max_new_tokens)

    generated = decode(output[0].tolist())

    response = generated[len(conversation):]

    if not(response.startswith("<me>")):

        if "<me>" in response:
            response = response.split("<me>")[0].strip()

        print("", response)

    conversation += response + "\n"