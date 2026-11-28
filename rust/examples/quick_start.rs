use crawlora_draftkings::{
    Client, DraftkingsCasinoDirectoryParams, ModelCasinoCasinoDirectoryResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .draftkings
        .casino_directory(Default::default())
        .await?;
    let data: ModelCasinoCasinoDirectoryResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
