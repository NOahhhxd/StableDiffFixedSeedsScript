# insert into     stable-diffusion-webui/modules/textual_inversion/ui.py -> before try
# (https://github.com/AUTOMATIC1111/stable-diffusion-webui/blob/master/modules/textual_inversion/ui.py)

embeddings = []

# def train_embedding(id_task, embedding_name, learn_rate, batch_size, gradient_step, data_root, log_directory, training_width, training_height, varsize, steps, clip_grad_mode, clip_grad_value, shuffle_tags, tag_drop_out, latent_sampling_method, use_weight, create_image_every, save_embedding_every, template_filename, save_image_with_stored_embedding, preview_from_txt2img, preview_prompt, preview_negative_prompt, preview_steps, preview_sampler_name, preview_cfg_scale, preview_seed, preview_width, preview_height)
for idx, emb in enumerate(embeddings):
    for i in range(3):
        if idx == 1:
            if i == 1:
                pass
            elif idx == 2:
                pass
            elif idx == 3:
                pass
        elif idx == 2:
            pass
        elif idx == 3:
            pass
        elif idx == 4:
            pass
        elif idx == 5:
            pass