//
//  Thing+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Thing+CoreDataProperties.h"

@implementation Thing (CoreDataProperties)

+ (NSFetchRequest<Thing *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Thing"];
}

@dynamic y;
@dynamic alpha;
@dynamic URL;

@end
