options(warn = -1)
library(readxl)
library(stats)
library(readr)
library(ggplot2)
library(nnet)
library(rpart)
library(caret)
library(dplyr)
require(e1071)
require(gmodels)
require(tidyverse)
setwd("C:/Users/srika/Documents/Codeathon7to7/sathvikPatil/LeadScore/")
# Read All Enquiries

Enquiry_Data= read_csv('Nandi Toyota Utrust Hosur Road-Non Trade-in.csv',show_col_types = FALSE)
#All_Seller_Enquiry<-read_excel("MAR 19 - JUL 21 SELLER ENQUIRY.xlsx")


# Replace all na in character variables with NULL
print(Enquiry_Data)
Enquiry_Data[sapply(Enquiry_Data,function(x) is.character(x) & is.na(x))]="NULL"
# Convert All character Variable to Factor
Enquiry_Data[sapply(Enquiry_Data, is.character)] <- lapply(Enquiry_Data[sapply(Enquiry_Data, is.character)],as.factor)
# Convert Class to Factor
Enquiry_Data$Status<-as.factor(Enquiry_Data$Status)
Enquiry_Data$Status=relevel(Enquiry_Data$Status, ref = "1")
# create 70%/30% for training and validation dataset

set.seed(1234)
trainIndex<- sample(1: nrow(Enquiry_Data), round(0.7*nrow(Enquiry_Data)))
Training_Data<-Enquiry_Data[trainIndex,]
Testing_Data<- Enquiry_Data[-trainIndex,]

# load the model
super_model <- readRDS('UTrust_NonTradeIn_DT_1.1.rds')

# Model dataset
Training_Data$"Predicted Class" <- predict(super_model,Training_Data,type ="class")
print(Training_Data)
Training_Data$"Predicted Probability" <- predict(super_model,Training_Data,type = "prob")
#Lift Table Calculation for Model Dataset
PredProb_Train=Training_Data$`Predicted Probability`[,2]
Actual_Train=Training_Data$Status
print(Actual_Train)
groups=10
if(is.factor(Actual_Train)) Actual_Train<-as.integer(as.character(Actual_Train))
if(is.factor(PredProb_Train)) PredProb_Train<-as.integer(as.numeric(PredProb_Train))
print(PredProb_Train)
helper=data.frame(cbind(Actual_Train,PredProb_Train))
print(helper)
helper[,"bucket"]=ntile(helper[,"PredProb_Train"],groups)
#helper$bucket=ntiles(helper, bins=groups)
print(helper)
gain_table_Train = helper %>% group_by(bucket) %>% 
summarise_at(vars(Actual_Train),funs(total=n(),totalresp=sum(., na.rm = T))) %>% mutate(Cumresp=cumsum(totalresp),Gain=Cumresp/sum(totalresp)*100,cumlift=Gain/(bucket*(100/groups)))

print(gain_table_Train)
cat("Confusion Matrix of Model Dataset")
cat("\n")
Training_Data$`Predicted Class`=relevel(Training_Data$`Predicted Class`, ref = "1")
print(colnames(Training_Data))
Predicted=Training_Data$"Predicted Class" 
Actual=Training_Data$Status
print(colnames(Actual))
CrossTable(Actual,Predicted)
c=confusionMatrix(Training_Data$`Predicted Class`, Training_Data$Status)
Accuracy=round((c$table[1,1]+c$table[2,2])/(c$table[1,1]+c$table[1,2]+c$table[2,1]+c$table[2,2])*100,2)
cat("--------------------------------------")
cat("\n")
cat("Classification Matrix")
cat("\n")
cat("--------------------------------------")
cat("\n")
cat("Accuracy=",Accuracy,paste0("%"))
cat("\n")
precision=round((c$table[1,1]/(c$table[1,1]+c$table[1,2]))*100,2)
cat("Precision=",precision,paste0("%"))
cat("\n")
recall=round((c$table[1,1]/(c$table[1,1]+c$table[2,1]))*100,2)
cat("Recall=",recall,paste0("%"))
cat("\n")
F1score=round(2*(precision*recall)/(precision+recall),2)
cat("F1-Score=",F1score,paste0("%"))
cat("\n")
# Validation dataset
Testing_Data$"Predicted Class" <- predict(super_model,Testing_Data,type ="class")
Testing_Data$"Predicted Prob" <- predict(super_model,Testing_Data,type ="prob")
#lift Table Calculation for Validation Dataset
PredProb_Test=Testing_Data$`Predicted Prob`[,2]
Actual_Test=Testing_Data$Status
groups=10
if(is.factor(Actual_Test)) Actual_Test<-as.integer(as.character(Actual_Test))
if(is.factor(PredProb_Test)) PredProb_Test<-as.integer(as.numeric(PredProb_Test))
helper=data.frame(cbind(Actual_Test,PredProb_Test))
print(helper)
helper[,"bucket"]=ntile(-helper[,"PredProb_Test"],groups)
gain_table_Test = helper %>% group_by(bucket) %>% 
  summarise_at(vars(Actual_Test),funs(total=n(),
                                      totalresp=sum(., na.rm = T))) %>% 
  mutate(Cumresp=cumsum(totalresp),Gain=Cumresp/sum(totalresp)*100,cumlift=Gain/(bucket*(100/groups)))

cat("\n")
cat("Confusion Matrix of Validation Dataset")
cat("\n")


Testing_Data$`Predicted Class`=relevel(Testing_Data$`Predicted Class`, ref = "1")
print(Testing_Data$Enq_Model)
print(colnames(Testing_Data))
Predicted=Testing_Data$`Predicted Class` 
Actual= Testing_Data$Status




write.csv(Testing_Data,'Nandi Toyota Utrust Hosur Road-Non Trade-in Prediction4.csv')


