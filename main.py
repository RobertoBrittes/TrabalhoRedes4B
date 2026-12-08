import streamlit as st

def validar_mascara(mascara: str):
    if mascara.startswith("/"):
        prefixo_str = mascara[1:]
        
        if prefixo_str.isdigit():
            prefixo = int(prefixo_str)
            if 0 <= prefixo <= 32:
                return True
        
        return False
    else:
        octetos = mascara.split(".")
        
        if len(octetos) != 4:
            return False
        
        for octeto in octetos:
            if not octeto.isdigit():
                return False
            
            valor = int(octeto)
            if valor < 0 or valor > 255:
                return False

        bits = ''.join(format(int(i), "08b") for i in octetos)
        if '01' in bits:
            return False
        return True 

def validar_endereco_ip(ip: str):
    octetos = ip.split(".")
    
    if len(octetos) != 4:
        return False
    
    for octeto in octetos:
        if not octeto.isdigit():
            return False
        
        valor = int(octeto)
        if valor < 0 or valor > 255:
            return False
    
    return True

st.title("<< Trabalho de Máscara de Rede >>")

ip = st.text_input("Insira o endereço IP:", placeholder="Ex: 192.168.245.113")
netmask = st.text_input("Insira a Máscara de Rede: ", placeholder="Ex: 255.255.255.0 ou /24")

if (validar_endereco_ip(ip) and validar_mascara(netmask)):
    # IP em binário
    splitedIp = ip.split(".")
    ip_binario = ".".join(format(int(i), "08b") for i in splitedIp)
    st.text("IP em binário: " + ip_binario)

    #Máscara em prefixo
    if netmask.startswith("/"):
        mascara_prefixo = int(netmask[1:])
        st.text("Máscara em prefixo: /" + str(mascara_prefixo))
    else:
        mascara_prefixo = sum(bin(int(i)).count("1") for i in netmask.split("."))
        st.text("Máscara em prefixo: /" + str(mascara_prefixo))

    #Máscara em decimal
    if netmask.startswith("/"):
        bits = "1" * int(netmask[1:]) + "0" * (32 - int(netmask[1:]))
        mascara_decimal = ".".join(str(int(bits[i:i+8], 2)) for i in range(0, 32, 8))
    else:
        mascara_decimal = ".".join(str(int(i)) for i in netmask.split("."))
    st.text("Máscara em decimal: " + mascara_decimal)
    netmask = mascara_decimal  # Atualiza a variável netmask para o formato decimal

    #Máscara em binário
    mascara_binario = ".".join(format(int(i), "08b") for i in netmask.split("."))
    st.text("Máscara em binário: " + mascara_binario)

    #Endereço de rede
    endereco_rede = ".".join(str(int(splitedIp[i]) & int(netmask.split(".")[i])) for i in range(4))
    if mascara_prefixo == 32 or mascara_prefixo == 31:
        st.text("Não há endereço de rede para prefixos /32 e /31.")
    else:
        st.text("Endereço de rede: " + endereco_rede)

    #Endereço de broadcast
    endereco_broadcast = ".".join(str(int(splitedIp[i]) | (255 - int(netmask.split(".")[i]))) for i in range(4))
    if mascara_prefixo == 32 or mascara_prefixo == 31:
            st.text("Não há endereço de broadcast para prefixos /32 e /31.")
    else:
        st.text("Endereço de broadcast: " + endereco_broadcast)

    #Quantidade de hosts
    if mascara_prefixo == 32 or mascara_prefixo == 31:
         quantidade_hosts = (2 ** (32 - mascara_prefixo))
    else:
        quantidade_hosts = (2 ** (32 - mascara_prefixo)) - 2
    st.text("Quantidade de hosts: " + str(quantidade_hosts))
    
    #Faixa de endereços válidos
    endereco_rede_slplit = endereco_rede.split(".")
    endereco_broadcast_split = endereco_broadcast.split(".")

    endereco_inicial = endereco_rede
    endereco_final = endereco_broadcast

    if mascara_prefixo != 32 and mascara_prefixo != 31:
        endereco_inicial = ".".join (str(int(endereco_rede_slplit[i]) + (1 if i == 3 else 0)) for i in range(4))
        endereco_final = ".".join(str(int(endereco_broadcast_split[i]) - (1 if i == 3 else 0)) for i in range(4))
        st.text("Hosts: " + endereco_inicial + " a " + endereco_final)
    elif mascara_prefixo == 32:
        st.text("Host único: " + endereco_inicial)
    else:
        st.text("Hosts: " + endereco_inicial + " a " + endereco_final)

else:
    st.error("Endereço IP ou Máscara de Rede inválidos. Por favor, insira valores válidos.")
