# Load necessary library
library(MCS)
### Normal data for testing Har family models with WTI

#ar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/ar.csv")
#har <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/har.csv")
#har_j <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/har_j.csv")
#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/char.csv")
#shar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/shar.csv")
#arq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/arq.csv")
#harq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/harq.csv")
#harq_f <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/harq_f.csv")

### Normal data for testing Har family models with Brent
#ar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/ar.csv")
#har <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/har.csv")
#har_j <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/har_j.csv")
#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/char.csv")
#shar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/shar.csv")
#arq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/arq.csv")
#harq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/harq.csv")
#harq_f <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/harq_f.csv")

### Total data for testing Har family models with WTI

#ar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/ar.csv")
#har <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/har.csv")
#har_j <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/har_j.csv")
#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/char.csv")
#shar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/shar.csv")
#arq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/arq.csv")
#harq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/harq.csv")
#harq_f <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/harq_f.csv")

### Total data for testing Har family models with Brent

#ar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/ar.csv")
#har <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/har.csv")
#har_j <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/har_j.csv")
#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/char.csv")
#shar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/shar.csv")
#arq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/arq.csv")
#harq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/harq.csv")
#harq_f <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/harq_f.csv")

### High volatility data for testing Har family models with WTI

#ar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/WTI/ar.csv")
#har <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/WTI/har.csv")
#har_j <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/WTI/har_j.csv")
#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/WTI/char.csv")
#shar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/WTI/shar.csv")
#arq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/WTI/arq.csv")
#harq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/WTI/harq.csv")
#harq_f <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/WTI/harq_f.csv")

### High volatility data for testing Har family models with Brent

ar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/ar.csv")
har <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/har.csv")
har_j <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/har_j.csv")
char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/char.csv")
shar <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/shar.csv")
arq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/arq.csv")
harq <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/harq.csv")
harq_f <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/harq_f.csv")

### Total data for testing Har family - sentiment models with WTI

#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/WTI/char.csv")
#textblob_pred <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/WTI/textblob.csv")
#vader <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/WTI/vader.csv")
#finbert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/WTI/finbert.csv")
#crudebert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/WTI/crudebert.csv")
#count <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/WTI/count.csv")

### Total data for testing Har family - sentiment models with Brent

#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_hars/Brent/char.csv")
#textblob_pred <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/Brent/textblob.csv")
#vader <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/Brent/vader.csv")
#finbert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/Brent/finbert.csv")
#crudebert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/Brent/crudebert.csv")
#count <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_total_sentiment/Brent/count.csv")

### Normal data for testing Har family - sentiment models with WTI

#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/WTI/shar.csv")
#textblob_pred <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/WTI/textblob.csv")
#vader <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/WTI/vader.csv")
#finbert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/WTI/finbert.csv")
#crudebert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/WTI/crudebert.csv")
#count <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/WTI/count.csv")

### Normal data for testing Har family - sentiment models with Brent

#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_hars/Brent/shar.csv")
#textblob_pred <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/Brent/textblob.csv")
#vader <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/Brent/vader.csv")
#finbert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/Brent/finbert.csv")
#crudebert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/Brent/crudebert.csv")
#count <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_normal_sentiment/Brent/count.csv")

### High volatility data for testing Har family - sentiment models with WTI

#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/WTI/arq.csv")
#textblob_pred <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/WTI/textblob.csv")
#vader <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/WTI/vader.csv")
#finbert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/WTI/finbert.csv")
#crudebert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/WTI/crudebert.csv")
#count <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/WTI/count.csv")

### High volatility data for testing Har family - sentiment models with Brent

#char <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_hars/Brent/har_j.csv")
#textblob_pred <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/Brent/textblob.csv")
#vader <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/Brent/vader.csv")
#finbert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/Brent/finbert.csv")
#crudebert <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/Brent/crudebert.csv")
#count <- read.csv("~/Documents/PhD_Documents/sentiment_methods/MCS_test/Loss_high_sentiment/Brent/count.csv")

# List of your data frames Har family methods

# Define the QLIKE function
qlike <- function(RV, pred) {
  ifelse(RV > 0 & pred > 0, RV / pred - log(RV / pred) - 1, NA)
}

# List of data frames

dataframes <- list(
  ar = ar, har = har, har_j = har_j, char = char, 
  shar = shar, arq = arq, harq = harq, harq_f = harq_f
)

#dataframes <- list(
#  char = char, textblob_pred = textblob_pred, vader = vader, finbert = finbert, 
#  crudebert = crudebert, count = count
#  )

# Step 1: Calculate QLIKE losses for each data frame
dataframes <- lapply(dataframes, function(df) {
  df$qlike <- qlike(df$RV, df$pred)
  return(df)
})

# Step 2: Identify valid rows where all models have valid QLIKE losses
# Combine all models' QLIKE losses into a single matrix
qlike_combined <- do.call(cbind, lapply(dataframes, function(df) df$qlike))

# Identify rows with no NA or negative QLIKE values across all models
valid_rows <- apply(qlike_combined, 1, function(row) all(!is.na(row) & row >= 0))

# Step 3: Filter data frames to keep only valid rows
filtered_dataframes <- lapply(dataframes, function(df) {
  df[valid_rows, ]
})

# Step 4: Create the loss matrix for MCS
qlike_losses <- lapply(filtered_dataframes, function(df) df$qlike)
loss_matrix <- do.call(cbind, qlike_losses)
colnames(loss_matrix) <- names(filtered_dataframes)

# Step 5: Validate the loss matrix
print(dim(loss_matrix))  # Check dimensions (rows > 0, columns = 8)
print(head(loss_matrix)) # Preview the first few rows

# Step 6: Run the MCS test
mcs_result <- MCSprocedure(
 loss_matrix,
  alpha = 0.05,
  B = 1000,
  statistic = "TR"
)

# Display MCS results
summary(mcs_result)