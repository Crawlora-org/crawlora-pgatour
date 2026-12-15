use crawlora_pgatour::{Client, ModelPgatourResponseDoc, PgatourScheduleParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .pgatour
        .schedule(PgatourScheduleParams {
            ..Default::default()
        })
        .await?;
    let data: ModelPgatourResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
