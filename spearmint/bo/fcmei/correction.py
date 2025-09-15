import math

def area_correction_sram( outneu=4, area=100 ):
    """ 
    This function works as correction term for designs without SRAM, needs : outneu, area     
    """

    # 2D-Conv accelerator memory information
    #[um^2 / bit]
    Acell = 0.4704
    Vdd = 0.9
    #Esram32k= (python3 -c "x = 0.03*( Vdd/0.5)**2; print(x)")
    NbanksINW = 8                    
    # Dw: larghezza di accesso in bit
    DwIN_W = 4
    NbanksOUT = 1
    DwOUT= 16
    double_buffer = 2
    # kernel size unused
    IN_ACT_ACC = 128
    #OUT_WIDTH_ACC = 1              
    # per il global buffer
    #IN_WIDTH_MAX= tile_height_conv2d_max

    Asram = 0
    Asram = ((IN_ACT_ACC/2 * NbanksINW * DwIN_W * double_buffer) \
                + (IN_ACT_ACC/2 * outneu * NbanksINW * DwIN_W * double_buffer) \
                + (outneu * NbanksOUT * DwOUT * double_buffer)) 
    Asram = Asram  * Acell * (10**(-3))**2
    #echo "Area mem: " Asram " mm^2"
    
    Area_Totale = area + Asram
    
    return Area_Totale

def latency_correction( inact=1024, outneu=4, latency_at_tb_0=1, latency_at_tb_1=1):
    sim = 1
    L_acc_conv_cycles_w_quantization_reconf_sim = latency_at_tb_1
    L_acc_conv_cycles_wo_quantization_reconf_sim = latency_at_tb_0


    ## constants
    in_act=1024
    out_act=1000

    N = 1
    M = 1

    OUT_CHAN = outneu

    tile_width_conv2d_max = 18
    tile_height_conv2d_max = 18

    CSTEPnew = 0
    CSTEPmain = 0 
    pipeOverhead = 0 

    tile_inputs_fc_max=inact
    if in_act > tile_inputs_fc_max:
        tile_inputs_fc=tile_inputs_fc_max
    else:
        tile_inputs_fc=inact
    
    tile_outputs_fc_max=outneu
    if out_act > tile_outputs_fc_max:
        tile_outputs_fc = tile_outputs_fc_max
    else:
        tile_outputs_fc=out_act
                
    #

    ia=tile_inputs_fc

    #

    interations_of_accelerator=math.ceil(in_act / tile_inputs_fc) * math.ceil(out_act / tile_outputs_fc)
    tiles_w_quantization=math.ceil(out_act / tile_outputs_fc)
    tiles_wo_quantization=(( interations_of_accelerator - tiles_w_quantization ))
    
    max_period=10
    #

    if sim == 1 :
        L_acc_conv_cycles_w_quantization_reconf = L_acc_conv_cycles_w_quantization_reconf_sim
        L_acc_conv_cycles_wo_quantization_reconf = L_acc_conv_cycles_wo_quantization_reconf_sim

    #

    L_layer_w_quantization_reconf =  L_acc_conv_cycles_w_quantization_reconf * tiles_w_quantization
    L_layer_wo_quantization_reconf = L_acc_conv_cycles_wo_quantization_reconf * tiles_wo_quantization
    print( "ciaone : ", tiles_w_quantization, tiles_wo_quantization)
    # 

    La_inch_outneu = L_layer_w_quantization_reconf + L_layer_wo_quantization_reconf

    #print(La_inch_outneu)

    
    # w quant2
    
    EN_QUANTIZATION=1
    oa=tile_outputs_fc
    NEW_OUT_NEU=oa if (oa % M == 0 or EN_QUANTIZATION == 0) else oa + (M - (oa % M))
    NEW_OUT_ACT=NEW_OUT_NEU
    # pipehw expression
    L_acc_fc_cycles= latency_at_tb_1
    L_layer_w_quantization_reconf=(( L_acc_fc_cycles * tiles_w_quantization ))
    
    # wo quant
    EN_QUANTIZATION=0
    oa=tile_outputs_fc
    NEW_OUT_NEU=oa if (oa % M == 0 or EN_QUANTIZATION == 0) else oa + (M - (oa % M))
    NEW_OUT_ACT=NEW_OUT_NEU
    # pipehw expression
    L_acc_fc_cycles= latency_at_tb_0
    L_layer_wo_quantization_reconf=(( L_acc_fc_cycles * tiles_wo_quantization ))
    # already evaluated in ns, due to possible diffent freqs of accellerator
    La_inact_outneu=(( L_layer_w_quantization_reconf + L_layer_wo_quantization_reconf ))
    
    return La_inact_outneu

def main():
    area = 100
    in_chan = 512
    out_chan = 1024
    lat_0 = 222
    lat_1 = 313
    a = latency_correction( inact=in_chan, outneu= out_chan, latency_at_tb_0=lat_0, latency_at_tb_1=lat_1)
    b = area_correction_sram( outneu=out_chan, area=area)
    print(a, b)
    # in bash script is : inch, outneu, area, lat0, lat1

if __name__ == '__main__':
    main()