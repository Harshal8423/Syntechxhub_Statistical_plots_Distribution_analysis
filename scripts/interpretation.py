def write_interpretation(df, output_file):
    skewness = df['Sales'].skew()
    description = df['Sales'].describe()


    with open(output_file, 'w') as f:
        f.write("The sales distribution shows moderate variability with visible outliers. ")
        f.write(f"The skewness value is {skewness:.2f}, indicating the direction of skew. ")
        f.write("Boxplots highlight differences between regions and reveal spread and median variations.")