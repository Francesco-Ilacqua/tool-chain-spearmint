import math

def area_correction_sram( outch, area ):
    """ 
    This function works as correction term for designs without SRAM, needs area, outch     
    """

    # 2D-Conv accelerator memory information
    #[um^2 / bit]
    Acell = 0.4704
    Vdd = 0.9
    #Esram32k= (python3 -c "x = 0.03*( Vdd/0.5)**2; print(x)")
    NbanksINW = 4
    # Dw: larghezza di accesso in bit
    DwIN_W = 4
    NbanksOUT = 1
    DwOUT= 16
    double_buffer = 2
    K_SIZE_MAX = 7
    # per la memoria interna all'acceleratore
    IN_WIDTH_ACC = K_SIZE_MAX 
    IN_CH_ACC = 4
    OUT_WIDTH_ACC = 1
    # per il global buffer
    #IN_WIDTH_MAX= tile_height_conv2d_max

    Asram = 0
    Asram += ( IN_WIDTH_ACC  * IN_WIDTH_ACC  * IN_CH_ACC  * NbanksINW  * DwIN_W  * double_buffer) 
    Asram += ( K_SIZE_MAX  * K_SIZE_MAX  * IN_CH_ACC  * outch  * NbanksINW  * DwIN_W  * double_buffer)
    Asram += ( OUT_WIDTH_ACC* OUT_WIDTH_ACC  * outch  * NbanksOUT * DwOUT  * double_buffer)
    Asram = Asram * Acell * (10**(-3))**2
    #echo "Area mem: " Asram " mm^2"
    
    if area != 0:
        Area_Totale = area + Asram
        return Area_Totale
    else:
        return None

def latency_correction( inch, outch, latency_at_tb_0, latency_at_tb_1):
    sim = 1
    L_acc_conv_cycles_w_quantization_reconf_sim = latency_at_tb_1
    L_acc_conv_cycles_wo_quantization_reconf_sim = latency_at_tb_0

    if (latency_at_tb_0 == None) or (latency_at_tb_1 == None):
        return None

    ## constants
    in_height=16
    in_width=16
    in_chan=256
    out_chan=256

    N = 1
    M = 1


    ## inputs
    #inch = 4
    #outch = 4
    
    OUT_CHAN = outch
    K_SIZE=3
    K_STRIDE=1
    PADDING="valid"

    tile_width_conv2d_max = 18
    tile_height_conv2d_max = 18

    CSTEPnew = 0
    CSTEPmain = 0 
    pipeOverhead = 0 


    if in_height > tile_height_conv2d_max:
        tile_height_conv2d = tile_height_conv2d_max
    else:
        tile_height_conv2d = in_height

    if in_width > tile_width_conv2d_max:
        tile_width_conv2d = tile_width_conv2d_max
    else:
        tile_width_conv2d = in_width
        
    if PADDING == "valid":
        OUT_WIDTH = math.ceil((tile_width_conv2d - K_SIZE + 1) / K_STRIDE)
    else:
        OUT_WIDTH = math.ceil(tile_width_conv2d / K_STRIDE)

    tile_input_channels_conv2d_max = inch
    if in_chan > tile_input_channels_conv2d_max:
        tile_input_channels_conv2d = tile_input_channels_conv2d_max
    else:
        tile_input_channels_conv2d = in_chan


    tile_output_channels_conv2d_max = outch
    if out_chan > tile_output_channels_conv2d_max:
        tile_output_channels_conv2d = tile_output_channels_conv2d_max
    else:
        tile_output_channels_conv2d = out_chan
                
    #

    ic = tile_input_channels_conv2d
    oc = tile_output_channels_conv2d

    #

    interations_of_accelerator = math.ceil(in_height / tile_height_conv2d) * math.ceil(in_width / tile_width_conv2d) * math.ceil(in_chan / tile_input_channels_conv2d) * math.ceil(out_chan / tile_output_channels_conv2d)

    #

    EN_QUANTIZATION = 1
    NEW_OUT_CHAN = oc if (oc % M == 0 or EN_QUANTIZATION == 0) else oc + (M - (oc % M))
    NEW_IN_CHAN = ic if (ic % N == 0) else ic + (N - (ic % N))
    L_acc_conv_cycles_w_quantization_reconf = (( OUT_WIDTH*OUT_WIDTH* ( OUT_CHAN+NEW_IN_CHAN/N*K_SIZE*K_SIZE+OUT_CHAN*(1-EN_QUANTIZATION)+NEW_OUT_CHAN*EN_QUANTIZATION ) + (3+(CSTEPnew-1)) + CSTEPmain + pipeOverhead ))

    EN_QUANTIZATION = 0
    NEW_OUT_CHAN = oc if (oc % M == 0 or EN_QUANTIZATION == 0) else oc + (M - (oc % M))
    NEW_IN_CHAN = ic if (ic % N == 0) else ic + (N - (ic % N))
    L_acc_conv_cycles_wo_quantization_reconf = (( OUT_WIDTH*OUT_WIDTH * ( OUT_CHAN+NEW_IN_CHAN /N*K_SIZE*K_SIZE+OUT_CHAN*(1-EN_QUANTIZATION)+NEW_OUT_CHAN*EN_QUANTIZATION ) + (3+(CSTEPnew-1)) + CSTEPmain + pipeOverhead ))

    if sim == 1 :
        L_acc_conv_cycles_w_quantization_reconf = L_acc_conv_cycles_w_quantization_reconf_sim
        L_acc_conv_cycles_wo_quantization_reconf = L_acc_conv_cycles_wo_quantization_reconf_sim

    tiles_w_quantization = interations_of_accelerator / math.ceil(out_chan / tile_output_channels_conv2d )

    tiles_wo_quantization = interations_of_accelerator - tiles_w_quantization 

    #

    L_layer_w_quantization_reconf =  L_acc_conv_cycles_w_quantization_reconf * tiles_w_quantization
    L_layer_wo_quantization_reconf = L_acc_conv_cycles_wo_quantization_reconf * tiles_wo_quantization
    # 

    La_inch_outch = L_layer_w_quantization_reconf + L_layer_wo_quantization_reconf

    #print(La_inch_outch)

    return La_inch_outch