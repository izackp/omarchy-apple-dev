//
//  DigitalDownloadLink+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "DigitalDownloadLink+CoreDataProperties.h"

@implementation DigitalDownloadLink (CoreDataProperties)

+ (NSFetchRequest<DigitalDownloadLink *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"DigitalDownloadLink"];
}

@dynamic createdAt;
@dynamic deletedAt;
@dynamic identifier;
@dynamic orderItemId;
@dynamic photoId;
@dynamic updatedAt;
@dynamic url;
@dynamic orderItemList;

@end
