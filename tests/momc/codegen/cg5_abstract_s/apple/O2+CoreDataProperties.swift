//
//  O2+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias O2CoreDataPropertiesSet = NSSet

extension O2 {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<O2> {
        return NSFetchRequest<O2>(entityName: "O2")
    }

    @NSManaged public var z: String?

}

extension O2 : Identifiable {

}
