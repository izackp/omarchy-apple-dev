//
//  StudioPromotion+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "StudioPromotion+CoreDataProperties.h"

@implementation StudioPromotion (CoreDataProperties)

+ (NSFetchRequest<StudioPromotion *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"StudioPromotion"];
}

@dynamic identifier;
@dynamic isEnabled;
@dynamic title;
@dynamic jobList;
@dynamic offer;

@end
