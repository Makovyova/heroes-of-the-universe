from diffusers import DDPMPipeline

pipe = DDPMPipeline.from_pretrained("ayhant/Pixel-Art-JRPG-Background-Generator")
image = pipe(batch_size=1, num_inference_steps=256).images[0]
image.save("background.png")