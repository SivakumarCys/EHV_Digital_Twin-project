import pandapower as pp

# 1. First, create the empty network object
net = pp.create_empty_network()

# 2. Define your Transformer data
trafo_data = {
    "sn_mva": 500,
    "vn_hv_kv": 400,
    "vn_lv_kv": 220,
    "vkr_percent": 0.26,
    "vk_percent": 12.0,
    "pfe_kw": 150,
    "i0_percent": 0.06,
    "shift_degree": 0
}

# 3. NOW you can use 'net' because it is defined
pp.create_std_type(net, data=trafo_data, name="ICT_400_220", element="trafo")

print("Network object 'net' initialized and Transformer type added!")