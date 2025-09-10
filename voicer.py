from gradio_client import Client, handle_file

client = Client("ResembleAI/Chatterbox")
result = client.predict(
		text_input="chair",
		audio_prompt_path_input=handle_file('Nanpan voice.m4a'),
		exaggeration_input=0.5,
		temperature_input=0.8,
		seed_num_input=0,
		cfgw_input=0.5,
		api_name="/generate_tts_audio"
)
print(result)