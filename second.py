def process_result(data):
        nested_values = ['desc','video','author','music','stats', 'authorStats',"challenges","duetInfo","textExtra",'stickerOnItem']
        skip_values = ['desc','challenges','duetDisplay','textExtra','stickerOnItem']
        #creating blank dictionary
        flattened_data ={}
        #loop through each vedio
        for idx,value in enumerate(data):
            flattened_data[idx]={}
            # looping through each vedio properties in each vedio
            for prop_idx,prop_value in value.items():
                #check if nested
                if prop_idx in nested_values:
                    if prop_idx in skip_values:
                        pass
                    else:
                        #loop through each nested property
                       if isinstance(prop_value, dict):
                        for nested_idx, nested_value in prop_value.items():
                            flattened_data[idx][prop_idx+'_'+nested_idx]=nested_value
                       else:
                            flattened_data[idx][prop_idx] = prop_value
                #if it's not nested add it back to the flattened dictionary
                else:
                    flattened_data[idx][prop_idx]=prop_value
        return flattened_data 
    