Weather api change: we switched becuase the old data didnt deliver 1-2 previous day forcast as this new data does. it allows us to not train on future data but keep the model honest with no leaks

Removed gusts and visabilty from api call due to it not being in the updated model. but the new model has old 1-2 day previous forcast data which is what we want
