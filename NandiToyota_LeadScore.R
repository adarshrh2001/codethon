
setwd("C:/Users/srika/Documents/Codeathon7to7/Frontend/")

options(warn = -1)

library(readxl)
library(svDialogs)

MasterFile=read.csv("Master_Models_Data.csv",header = T,check.names = F)

args = commandArgs(trailingOnly=TRUE)
var1 <- strtoi(args[1])

if(var1 %in% MasterFile$Modelid){
  source("LeadScoring.R")}else
    print("invalid ID")


  