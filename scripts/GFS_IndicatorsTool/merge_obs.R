library("rjson")

input <- fromJSON(file = file.path(outputFolder, "input.json"))

read_points <- function(path) {
  obs <- read.delim(path, sep = "\t", header = TRUE, row.names = 1, quote = "", comment.char = "")
  data.frame(
    decimallongitude = as.numeric(obs$decimallongitude),
    decimallatitude = as.numeric(obs$decimallatitude),
    year = as.integer(obs$year)
  )
}

gbif <- read_points(as.character(unlist(input$gbif_obs))[1])   # text[] input: a path, or a one-element array
custom <- read_points(input$custom_obs)
gbif$source <- rep("gbif", nrow(gbif))
custom$source <- rep("custom", nrow(custom))

merged <- rbind(gbif, custom)

# Every GBIF point is kept, so merging no new custom points reproduces the GBIF-only run.
# Custom points that repeat an existing coordinate are dropped.
key <- paste(merged$decimallongitude, merged$decimallatitude)
merged <- merged[seq_along(key) <= nrow(gbif) | !duplicated(key), ]
rownames(merged) <- NULL

print(paste("GBIF points:", nrow(gbif), "| custom points added:", sum(merged$source == "custom"), "of", nrow(custom)))

path <- file.path(outputFolder, "merged_obs.tsv")
write.table(merged, path, sep = "\t", quote = FALSE)

output <- list("species_obs" = path)

jsonData <- toJSON(output, indent = 2)
write(jsonData, file.path(outputFolder, "output.json"))
