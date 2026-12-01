//
//  CameraClipManaged+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "CameraClipManaged+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface CameraClipManaged (CoreDataProperties)

+ (NSFetchRequest<CameraClipManaged *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSString *objectIds;
@property (nullable, nonatomic, copy) NSNumber *recordBeginA;
@property (nullable, nonatomic, copy) NSNumber *recordBeginB;
@property (nullable, nonatomic, copy) NSNumber *recordEndA;
@property (nullable, nonatomic, copy) NSNumber *recordEndB;
@property (nullable, nonatomic, copy) NSNumber *thumbTimeA;
@property (nullable, nonatomic, copy) NSNumber *thumbTimeB;
@property (nullable, nonatomic, copy) NSString *thumbUrl;
@property (nullable, nonatomic, copy) NSString *time;
@property (nullable, nonatomic, retain) AlertNotification *alert;

@end

NS_ASSUME_NONNULL_END
