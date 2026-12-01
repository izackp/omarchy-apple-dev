//
//  BackgroundCollection+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "BackgroundCollection+CoreDataProperties.h"

@implementation BackgroundCollection (CoreDataProperties)

+ (NSFetchRequest<BackgroundCollection *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"BackgroundCollection"];
}

@dynamic backgroundCount;
@dynamic createdAt;
@dynamic identifier;
@dynamic labId;
@dynamic name;
@dynamic studioId;
@dynamic updatedAt;
@dynamic firstBackground;
@dynamic jobList;

@end
